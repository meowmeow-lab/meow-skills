---
name: meow-delegate
description: 当用户要求招财喵通过 Orca、WorkBuddy 或豆包 CLI 派发任务时使用，交付派单回执和验收结果。不用于直接完成业务任务、代登录或发布内容。
---

# meow-delegate

1. 明确任务目标、材料范围、交付和验收。检查用户授权。默认把公开来源核查、文案第二意见和已公开作品评审写成只读任务。工作区现有文件保留。个人照片、账号资料或未公开文档只在用户明确授权给指定处理方时传入。
2. 读 [本机派单接口](references/local-dispatch.md)。选一个执行者。Orca 用已确认的协调会话派出可回报的 Worker。WorkBuddy 和豆包通过各自的 CLI 执行单轮文字任务，两边各自验证登录。执行失败时保留原回执和已完成的独立任务。
3. Orca 收到 accepted 后用 request ID 等待，协调会话派 Worker 时继续看 Dispatch 的结题状态。其它 CLI 收到 JSON 回执后核对实际回复。续接必须使用原 Runner 的会话 ID。未确认上次送达情况时先查原回执。
4. 对每份结果复核实际内容、文件和测试，再回报验收状态与阻塞。主 Agent 对最终输出负责。
