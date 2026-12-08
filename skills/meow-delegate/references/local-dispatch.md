# 本机派单接口

Python 3.10+。运行前已有相应 CLI，路径可由显式参数传入。任务文件为 UTF-8 文本，写清目标、允许输入、完成标准、回报格式。记录目录由调用方指定，每单写一个新目录。

```powershell
python .\scripts\dispatch.py send orca .\brief.md --coordinator orca_session_id:<id> --records .\receipts --dry-run
python .\scripts\dispatch.py send orca .\brief.md --coordinator orca_session_id:<id> --records .\receipts
python .\scripts\dispatch.py wait <request-id> --records .\receipts
```

通过 Orca CLI 查找用户已授权使用的协调会话，再把它的 ID 填入命令。对于受监督任务，在 brief 中要求协调者使用 Orca Worker，并回报 Run、Dispatch 和结题状态。

```powershell
python .\scripts\dispatch.py send workbuddy .\brief.md --cli "C:\...\codebuddy-lite-wb.mjs" --records .\receipts
python .\scripts\dispatch.py send doubao .\brief.md --cli "C:\...\doubao.exe" --records .\receipts
```

WorkBuddy 使用计划模式，关闭内置工具并只加载下发的空 MCP 配置。豆包使用 ask_always，任务文本明确限定为纯文字并在单独空目录中运行。两者持续使用用户各自的官方登录。CLI 报认证错误时记录 `login_required`，等待用户端认证。对可续接的外部会话传 `--resume <id>`，先核对原回执的 Runner。包装器记录 CLI 原始输出和摘要，工作目录里的任何无关资产都无需作为输入。

Orca 的 accepted 是送达回执，完成需等 request 或查看被派发的 Worker。wait 超时只意味着仍未观察到结果。保存 request ID，再使用同一 ID 等待。出现中断且无法确认发送状态时，先查 Orca 原会话和运行记录。
