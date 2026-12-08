"""Exercise the command-line interface with local fonts and a synthetic alpha layer."""

import argparse
import importlib.util
import json
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--title-font", type=Path, required=True)
    parser.add_argument("--display-font", type=Path, required=True)
    parser.add_argument("--sample", default="Meow Cover")
    parser.add_argument("--proof-dir", type=Path)
    args = parser.parse_args()
    script = Path(__file__).resolve().parents[1] / "scripts" / "render.py"
    spec = importlib.util.spec_from_file_location("meow_render", script)
    renderer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(renderer)
    dot = Image.new("RGBA", (20, 20))
    ImageDraw.Draw(dot).rectangle((7, 7, 12, 12), fill="#444444")
    outlined = renderer.outline_asset(dot, 4)
    assert outlined.size == (28, 28)
    assert outlined.getpixel((14, 14)) == (68, 68, 68, 255)
    white = outlined.getpixel((9, 14))
    assert white[:3] == (255, 255, 255) and white[3] > 200
    assert outlined.getpixel((0, 0))[3] == 0
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        portrait = Image.new("RGBA", (320, 280))
        shape = ImageDraw.Draw(portrait)
        shape.ellipse((85, 30, 235, 180), fill="#888888")
        shape.rounded_rectangle((20, 150, 299, 279), radius=50, fill="#888888")
        portrait.save(root / "portrait.png")
        Image.new("RGB", (480, 270), "#565656").save(root / "frame.png")
        job = {"schema": 1, "style": "unapproved.json",
               "fonts": {"title": str(args.title_font.resolve()), "display": str(args.display_font.resolve())},
               "images": {"portrait": "portrait.png", "frame": "frame.png"},
               "text": {"title": args.sample, "edition": "Unfinished Melody"}}
        job_path = root / "job.json"

        def run(output, *options, expected=0):
            variants = [options[options.index("--variant") + 1]] if "--variant" in options else None
            try:
                renderer.render(job_path, output.absolute(), variants, "--proof" in options)
            except (ValueError, OSError) as error:
                if expected == 2:
                    return str(error)
                raise
            assert expected == 0, f"Expected render to fail for {output.name}"

        job_path.write_text(json.dumps(job), encoding="utf-8")
        (root / "unapproved.json").write_text('{"schema":1,"status":"draft"}', encoding="utf-8")
        assert "approved style" in run(root / "draft", expected=2)
        first = args.proof_dir or root / "first"
        second = root / "second"
        run(first, "--proof")
        run(second, "--proof", "--variant", "16x9")
        assert (first / "16x9.png").read_bytes() == (second / "16x9.png").read_bytes()
        report = json.loads((first / "manifest.json").read_text(encoding="utf-8"))
        assert [entry["size"] for entry in report["outputs"]] == [[960, 1280], [1280, 960], [1280, 720]]
        assert set(report["image_sha256"]) == {"frame", "portrait"}
        with Image.open(first / "16x9.png") as image:
            assert image.getpixel((1100, 685)) == (136, 136, 136)
            assert image.getpixel((880, 220)) == (222, 222, 222)
        assert "new output directory" in run(first, "--proof", expected=2)
        style = json.loads((script.parents[1] / "tests" / "proof-style.json").read_text(encoding="utf-8"))
        style["status"] = "approved"
        (root / "unapproved.json").write_text(json.dumps(style), encoding="utf-8")
        run(root / "production", "--variant", "16x9")
        with Image.open(root / "production" / "16x9.png") as image:
            assert image.getpixel((0, 719)) == (239, 239, 239)
        job["text"]["title"] = args.sample[:1] * 300
        job_path.write_text(json.dumps(job), encoding="utf-8")
        assert "does not fit" in run(root / "overflow", "--proof", expected=2)
        assert not (root / "overflow").exists()
        job["text"]["title"] = "\U0010ffff"
        job_path.write_text(json.dumps(job), encoding="utf-8")
        assert "missing glyphs" in run(root / "glyph", "--proof", expected=2)
        assert not (root / "glyph").exists()
    print("meow-cover smoke passed")


if __name__ == "__main__":
    main()
