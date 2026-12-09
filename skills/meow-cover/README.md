# meow-cover

用人物图、视频截图和标题，生成喵喵的乐谱海报封面。内置粉米色模板、五线谱和小人小猫。支持小红书、抖音、视频号和 B 站。

## 安装到 Agent

通过 [Skills CLI](https://github.com/vercel-labs/skills) 把 Skill 安装到当前项目。需要 Node.js 和 npm。

```sh
npx skills add meowmeow-lab/meow-skills --skill meow-cover -a codex -a claude-code
```

只用一个 Agent 时，保留对应的 `-a` 参数即可。安装后开一个新对话，提供人物图、视频截图和文案，例如：

> 使用 meow-cover。这是人物照片和视频截图。主标题用「做一张品牌封面」，请输出小红书和 B 站的版本。

其他 Agent 可以下载完整目录，把 [SKILL.md](SKILL.md) 作为入口，并使用其本地文件和命令执行能力加载配方、运行脚本。

## 本地运行

需要 Python 3.10 或更新版本。准备透明底人物 PNG、视频截图、中文标题字体和拉丁斜体字体。模板的原版字形可从 [JasonHandwriting](https://github.com/jasonhandwriting/JasonHandwriting) 和 [Instrument Serif](https://github.com/google/fonts/tree/main/ofl/instrumentserif) 获取。字体文件由使用者准备。

在 Windows PowerShell 中，先进入本技能目录，再安装依赖：

```powershell
cd skills/meow-cover
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

按[任务 JSON 示例](references/rendering.md)创建 `job.json`，填入素材、字体和标题，然后运行：

```powershell
.\.venv\Scripts\python.exe .\scripts\render.py .\job.json --output .\result
```

默认生成 3:4、4:3 和 16:9 的 PNG，外加记录图像尺寸和素材哈希的清单。用 `--platform xiaohongshu`、`--platform douyin`、`--platform wechat-channels` 或 `--platform bilibili` 选平台。安装依赖后，渲染可离线运行。有普通人物照片时，可先按[本地抠图流程](references/portrait-cutout.md)生成透明 PNG。

## 修改模板

从 [brand-style.json](references/brand-style.json) 调整配色、画幅和图层，参考[品牌与验收规范](references/brand-style.md)检查音符、人物轮廓、截图底边和标题安全区。测试命令见[本地渲染接口](references/rendering.md)。

## 许可证

代码、文档、模板和五线谱资产按 [MIT](LICENSE) 发布。小人小猫插画是 [Meow 品牌素材](ASSETS.md)，用于还原原版模板。自有品牌的衍生模板可替换该图层。
