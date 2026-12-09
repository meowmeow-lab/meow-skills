# meow-skills

喵喵的 Agent Skills：把封面设计、角色真人化、任务委派和闲鱼筛选整理成可复用的工作方法。

## 技能目录

| 技能 | 用途 | 入口 |
| --- | --- | --- |
| `meow-anime-to-real` | 从二次元角色定脸、制作设定表，到换装与摄影成片 | [使用说明](skills/meow-anime-to-real/README.md) · [图片对照](examples/anime-to-real/README.md) |
| `meow-cover` | 用人物、截图和标题制作品牌封面 | [使用说明](skills/meow-cover/README.md) |
| `meow-delegate` | 通过本机 Agent CLI 委派任务并检查回执 | [技能入口](skills/meow-delegate/SKILL.md) |
| `meow-xianyu-deal-hunter` | 检查闲鱼商品、卖家和交易凭证 | [使用说明](skills/meow-xianyu-deal-hunter/README.md) |

## 安装

需要 Node.js 和 npm。先列出技能，再选择要安装的一项：

```bash
npx skills add meowmeow-lab/meow-skills --list
npx skills add meowmeow-lab/meow-skills --skill meow-anime-to-real -a codex
```

Claude Code 将 `-a codex` 换成 `-a claude-code`。手动安装时，复制完整技能目录到项目的 `.agents/skills/` 或 `.claude/skills/`，然后新开会话。

每个技能通过 `SKILL.md` 加载配套说明和脚本。生图、浏览器操作等能力仍由运行它的 Agent 环境提供。

## 作品示例

| 动漫服装参考 | AI 真人化 · 极光之吻 v2 |
| --- | --- |
| ![星宫莓极光之吻动漫参考](examples/anime-to-real/ichigo-aurora-anime.jpg) | ![星宫莓极光之吻AI生成图](examples/anime-to-real/ichigo-aurora-v2-generated.png) |

[查看完整图库](examples/anime-to-real/README.md) · [浏览全部示例](examples/README.md)

## 开发与授权

[闲鱼离线测试](docs/xianyu-testing.md)供修改筛选规则时使用，测试数据为虚构商品。

代码和文档见 [MIT License](LICENSE)。[品牌插画](skills/meow-cover/ASSETS.md)与[动漫参考及生成示例](examples/anime-to-real/ASSETS.md)另有说明。
