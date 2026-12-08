# 本地渲染接口

Windows PowerShell，从本 Skill 目录运行。使用 Python 3.10+。安装依赖后，渲染过程只使用本地文件。

```powershell
python -m venv .venv-meow
.\.venv-meow\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-meow\Scripts\python.exe .\scripts\render.py .\job.json --output .\result
```

任务文件示例。路径相对于任务 JSON，也可使用绝对路径。字体支持单字体 TTF、OTF、WOFF、WOFF2。人物与截图使用本地位图。人物 PNG 的透明度会保留。

```json
{
  "schema": 1,
  "fonts": {"title": "local/chinese.woff2", "display": "local/latin-italic.woff2"},
  "images": {"portrait": "local/portrait.png", "article": "local/frame.png"},
  "text": {"ai": "AI", "era": "时代", "poster_title": "做一张\n品牌封面", "context": "本地封面工作流示例"}
}
```

配方使用 `schema: 1`。确认后由维护者写入 `status: "approved"`。全局 `palette` 提供颜色角色，每个 `variants` 条目有尺寸 `size`、底色角色 `background` 和从底到顶的 `layers`。图层 `box` 为 `[x, y, width, height]`。文字层取 `field`、`font`、`color`、`min_size`、`max_size` 和可选 `align`。位图层取 `field` 与 `fit`，截图使用 `contain` 保留完整内容或确认后用 `crop`。人物层使用 `contain`、`anchor: "bottom-right"`，画幅配方负责固定右下角容器。矩形层取 `color`，可用窄矩形实现细线。完整字段见 [技术测试配方](../tests/proof-style.json)。

传 `--variant 4x3` 仅渲染该版，可重复传参选择多个画幅。候选配方填 `status: "draft"` 并传 `--draft`，输出清单标为草稿。传 `--proof` 使用有水印的技术配方。输出目录必须为新目录，整批 PNG 校验后才发布，失败时修复原因后重跑。清单含画幅、输出哈希、字体与素材哈希、实际字号以及 Pillow/FreeType 版本。文字溢出时优先手动给出语义断行。缺字时检查配置的字体文件，保留网站同字体的前提下确认补字方案。

默认使用随 Skill 提供的 `references/brand-style.json` 和配方内置的小人小猫、五线谱图片。任务传网站字体文件、当前的透明人像与截图。示例的 `ai` 和 `era` 是英文、中文引题，按每期主题填写。主标题用显式换行。自定义配方可用任务文件中的 `style` 覆盖。

`--platform xiaohongshu` 选 3:4，`--platform douyin` 或 `--platform wechat-channels` 选 3:4 加 4:3，`--platform bilibili` 选 4:3 加 16:9，`--platform bilibili-space` 只选 16:9。重复指定平台时，共用画幅只渲染一次。也可用 `--variant` 单选画幅。

有视频但没截图时，可在用户选定时间点提取一帧，例如 `ffmpeg -n -ss 12.5 -i ".\clip.mp4" -frames:v 1 ".\frame.png"`。截图已齐时渲染无需 FFmpeg。

给透明人物图层配置 `"white_outline_px": 6` 可沿 alpha 边缘描白。描边厚度以输出像素计，包含在图层的 box 内。配方按画幅分别设定 box、标题断行和人物大小。

技术验收用 `python .\tests\smoke.py --title-font <本地字体> --display-font <本地字体>`。两条路径都可以指向同一测试字体。实际中文字体用 `--sample "你好，我是喵喵"` 单独验证。可选 `--proof-dir` 保留测试图供目检。
