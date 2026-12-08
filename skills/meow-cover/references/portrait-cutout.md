# 本地人物抠图

照片背景复杂时，可用在 Windows 实测的 rembg 和 BiRefNet-General-Lite 生成初始 Alpha。方法参考 GitHub 的 remove-background Skill，模型通过 rembg 的公开发布下载。图片推理和修边在本机执行。 [remove-background Skill](https://github.com/karotkriss/remove-background/blob/e71931c020b1bb536ddac9018119e4484ad175f2/skills/remove-background/SKILL.md) · [rembg](https://github.com/danielgatis/rembg) · [BiRefNet](https://github.com/ZhengPeng7/BiRefNet)

## 初始蒙版

抠图和封面渲染依赖分别安装。创建独立环境，用项目路径保存模型缓存。下面的命令使用公开模型，首次运行需要约 224 MB 下载。给输出使用新的文件名。

```powershell
python -m venv .venv-cutout
.\.venv-cutout\Scripts\python.exe -m pip install "rembg[cpu,cli]==2.0.89"
$env:U2NET_HOME = Join-Path (Get-Location).Path 'cutout-models'
.\.venv-cutout\Scripts\rembg.exe i -m birefnet-general-lite portrait.jpg portrait-alpha.png
```

## 处理困难边缘

1. 把透明 PNG 放在深灰、暖白两种底色上，以原尺寸看头发、指尖、袖子和两臂间的孔洞。模型把相连的背景识别为前景时，按真实的衣袖或手指边界补排除区。本期初始蒙版保留了贴着左手的粉色挂布，局部排除后才用于封面。
2. 对边缘使用 Alpha 抠像与前景去色。直接运行 rembg 的全尺寸默认抠像若内存吃紧，可改为局部边界处理，或用 PyMatting 的闭式 Alpha 求解加 Jacobi 预条件器。检查修边后颜色是否仍贴合原照片。
3. 确认完再加白色描边。先完成无描边 PNG，并单独保存；描边后的封面不能作为后续抠图输入。人物需要在下方淡出或裁切时，仅在构图要求的位置操作。
