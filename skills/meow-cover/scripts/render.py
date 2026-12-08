"""Render a local cover recipe to PNG files and a reproducibility manifest."""

import argparse
import hashlib
import io
import json
import re
import tempfile
from pathlib import Path

import PIL
from fontTools.ttLib import TTFont, TTLibError
from PIL import Image, ImageColor, ImageDraw, ImageFilter, ImageFont, ImageOps, features


ROOT = Path(__file__).resolve().parents[1]
PLATFORM_SLOTS = {
    "xiaohongshu": ("3x4",),
    "douyin": ("3x4", "4x3"),
    "wechat-channels": ("3x4", "4x3"),
    "bilibili": ("4x3", "16x9"),
    "bilibili-space": ("16x9",),
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load_recipe(path):
    raw = path.read_bytes()
    recipe = json.loads(raw.decode("utf-8-sig"))
    if recipe.get("schema") != 1:
        raise ValueError(f"{path.name}: expected schema 1")
    return recipe, digest(raw)


def box(values, size):
    x, y, width, height = values
    if (any(type(value) is not int for value in values) or min(x, y) < 0
            or min(width, height) < 1 or x + width > size[0] or y + height > size[1]):
        raise ValueError(f"Box {values} exceeds canvas {size}")
    return x, y, width, height


def read_font(path, cached):
    if path not in cached:
        data = path.read_bytes()
        with TTFont(io.BytesIO(data), recalcTimestamp=False) as face:
            cmap = set(face.getBestCmap() or {})
            data_for_render = data
            try:
                ImageFont.truetype(io.BytesIO(data), 32)
            except OSError:
                if not face.flavor:
                    raise
                face.flavor = None
                stream = io.BytesIO()
                face.save(stream)
                data_for_render = stream.getvalue()
        cached[path] = data_for_render, cmap, digest(data)
    return cached[path]


def outline_asset(asset, stroke):
    padded = Image.new("RGBA", (asset.width + 2 * stroke, asset.height + 2 * stroke))
    padded.paste(asset, (stroke, stroke))
    alpha = padded.getchannel("A").filter(ImageFilter.MaxFilter(stroke * 2 + 1))
    outline = Image.new("RGBA", padded.size, "white")
    outline.putalpha(alpha.filter(ImageFilter.GaussianBlur(0.8)))
    return Image.alpha_composite(outline, padded)


def draw_text(draw, layer, content, area, font_path, fonts, color):
    x, y, width, height = area
    font_data, cmap, _ = read_font(font_path, fonts)
    if not isinstance(content, str) or not content.strip():
        raise ValueError(f"{layer['field']}: expected non-empty text")
    lines = content.split("\n")
    if any(not line.strip() for line in lines):
        raise ValueError(f"{layer['field']}: empty line")
    missing = sorted({char for char in content if char != "\n" and ord(char) not in cmap})
    if missing:
        raise ValueError(f"{font_path.name}: missing glyphs {' '.join(missing[:12])}")
    minimum, maximum = layer["min_size"], layer["max_size"]
    if not 1 <= minimum <= maximum <= 512:
        raise ValueError("font size range must be within 1–512")
    def measure(point_size):
        face = ImageFont.truetype(io.BytesIO(font_data), point_size)
        spacing = point_size // 5
        bounds = draw.multiline_textbbox((0, 0), content, font=face, spacing=spacing, align=align)
        left, top, right, bottom = bounds
        return right - left <= width and bottom - top <= height, face, spacing, bounds

    align = layer.get("align", "left")
    fits, face, spacing, bounds = measure(minimum)
    if not fits:
        raise ValueError(f"{layer['field']}: text does not fit. Add deliberate line breaks or enlarge the box.")
    chosen = minimum
    low, high = minimum + 1, maximum
    while low <= high:
        point_size = (low + high) // 2
        fits, candidate, candidate_spacing, candidate_bounds = measure(point_size)
        if fits:
            chosen, face, spacing, bounds = point_size, candidate, candidate_spacing, candidate_bounds
            low = point_size + 1
        else:
            high = point_size - 1
    left, top, right, _ = bounds
    ink_width = right - left
    inset = {"left": 0, "center": (width - ink_width) // 2, "right": width - ink_width}[align]
    draw.multiline_text((x + inset - left, y - top), content, font=face,
                        spacing=spacing, align=align, fill=color)
    return chosen


def render(job_path, output, requested=None, proof=False, *, draft=False):
    job, job_hash = load_recipe(job_path)
    if proof:
        style_path = ROOT / "tests" / "proof-style.json"
    elif "style" in job:
        style_path = job_path.parent / job["style"]
    else:
        style_path = ROOT / "references" / "brand-style.json"
    style, style_hash = load_recipe(style_path)
    required_status = "proof" if proof else "draft" if draft else "approved"
    if style.get("status") != required_status:
        raise ValueError("Production requires an approved style recipe. Use --draft for candidate recipes or --proof for the test fixture.")
    if output.exists() or output.is_symlink():
        raise FileExistsError(f"Use a new output directory: {output}")
    variants = requested or list(style["variants"])
    if not variants or len(set(variants)) != len(variants):
        raise ValueError("Choose one or more unique variants")
    fonts = {}
    source_images = {}
    images = {}
    reports = []
    palette = {role: ImageColor.getrgb(value) for role, value in style["palette"].items()}
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".meow-cover-", dir=output.parent) as temp:
        staging = Path(temp) / "result"
        staging.mkdir()
        for key in variants:
            if re.fullmatch(r"[1-9][0-9]*x[1-9][0-9]*", key) is None:
                raise ValueError(f"Invalid ratio key: {key}")
            ratio_width, ratio_height = map(int, key.split("x"))
            variant = style["variants"][key]
            size = tuple(variant["size"])
            if (len(size) != 2 or any(type(n) is not int or not 64 <= n <= 4096 for n in size)
                    or size[0] * ratio_height != size[1] * ratio_width):
                raise ValueError(f"{key}: invalid dimensions {size}")
            canvas = Image.new("RGB", size, palette[variant["background"]])
            draw = ImageDraw.Draw(canvas)
            resolved = []
            for layer in variant["layers"]:
                area = box(layer["box"], size)
                x, y, width, height = area
                kind = layer["kind"]
                if kind == "text":
                    field = layer["field"]
                    role = layer["font"]
                    font_path = (job_path.parent / job["fonts"][role]).resolve()
                    point_size = draw_text(draw, layer, job["text"][field], area, font_path, fonts, palette[layer["color"]])
                    resolved.append({"field": field, "font_sha256": fonts[font_path][2], "size": point_size})
                elif kind == "rect":
                    draw.rectangle((x, y, x + width - 1, y + height - 1), fill=palette[layer["color"]])
                elif kind == "image":
                    field = layer["field"]
                    if field in job.get("images", {}):
                        path = (job_path.parent / job["images"][field]).resolve()
                    else:
                        path = (style_path.parent / style["images"][field]).resolve()
                    if path not in images:
                        data = path.read_bytes()
                        with Image.open(io.BytesIO(data)) as opened:
                            images[path] = ImageOps.exif_transpose(opened).convert("RGBA"), digest(data)
                    source, source_images[field] = images[path]
                    stroke = layer.get("white_outline_px", 0)
                    if type(stroke) is not int or not 0 <= stroke <= 24 or 2 * stroke >= min(width, height):
                        raise ValueError(f"{field}: invalid white_outline_px")
                    target = (width - 2 * stroke, height - 2 * stroke)
                    if layer["fit"] == "crop":
                        asset = ImageOps.fit(source, target, Image.Resampling.LANCZOS)
                    elif layer["fit"] == "contain":
                        asset = ImageOps.contain(source, target, Image.Resampling.LANCZOS)
                    else:
                        raise ValueError("Image fit must be crop or contain")
                    if stroke:
                        if source.getchannel("A").getextrema() != (0, 255):
                            raise ValueError(f"{field}: white outline requires a transparent cutout")
                        asset = outline_asset(asset, stroke)
                    if layer.get("anchor") == "bottom-right":
                        position = x + width - asset.width, y + height - asset.height
                    else:
                        position = x + (width - asset.width) // 2, y + (height - asset.height) // 2
                    canvas.paste(asset, position, asset)
                else:
                    raise ValueError(f"Unsupported layer: {kind}")
            if proof:
                draw.rectangle((0, size[1] - 28, size[0] - 1, size[1] - 1), fill="white")
                draw.text((10, size[1] - 22), "TECHNICAL PROOF", fill="black")
            name = f"{key}.png"
            path = staging / name
            canvas.save(path, format="PNG")
            with Image.open(path) as done:
                if done.size != size:
                    raise ValueError(f"{name}: output dimensions changed")
                done.load()
            reports.append({"file": name, "size": size, "sha256": digest(path.read_bytes()), "text_layers": resolved})
        manifest = {"schema": 1, "mode": required_status if required_status != "approved" else "production",
                    "job_sha256": job_hash, "style_sha256": style_hash, "image_sha256": source_images,
                    "pillow": PIL.__version__, "freetype": features.version_module("freetype2"), "outputs": reports}
        (staging / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        # Windows fails if the destination exists. POSIX also rejects a pre-existing nonempty result.
        staging.rename(output)
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--variant", action="append")
    selection.add_argument("--platform", action="append", choices=PLATFORM_SLOTS,
                           help="Select the cover slot for the named publishing destination")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--proof", action="store_true")
    mode.add_argument("--draft", action="store_true")
    args = parser.parse_args()
    variants = list(dict.fromkeys(key for platform in args.platform for key in PLATFORM_SLOTS[platform])) if args.platform else args.variant
    try:
        render(args.job.resolve(), args.output.absolute(), variants, args.proof, draft=args.draft)
    except (ValueError, OSError, KeyError, TypeError, AttributeError, TTLibError, Image.DecompressionBombError) as error:
        parser.exit(2, f"meow-cover: {error}\n")
    print(args.output / "manifest.json")


if __name__ == "__main__":
    main()
