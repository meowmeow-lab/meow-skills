# 技能查找与浏览器验收

优先按调用名从当前会话的技能清单定位。手动安装时，可检查项目的 `.agents/skills/` 或 `.claude/skills/`。React 性能与组件架构技能的目录名有时分别为 `react-best-practices` 和 `composition-patterns`，以 `SKILL.md` 中的 `name` 为准。

辅助技能缺失时，使用项目已有工具和对应版本的官方文档。网站验收优先复用项目配置的 Playwright 或当前环境可用的浏览器。首次使用 Playwright 时，先确认依赖和对应浏览器已经安装，再检查桌面与移动尺寸、表单反馈、键盘操作和关键用户路径。
