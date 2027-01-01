---
category: "open-source"
summaryEn: "Agent-ledger describes local recording, frozen-tool replay and trajectory comparison for investigating where agent runs diverge."
summaryZh: "agent-ledger 通过本地记录、冻结工具回放和轨迹比较，提供排查 Agent 运行分叉的思路。"
tags: ["agent-ledger", "agent", "replay"]
titleEn: "Agent-ledger aims to find where two agent runs first diverge"
titleZh: "排查 Agent 路径时，agent-ledger 试着找出首次分叉点"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2027-01-01T16:00:23+08:00"
sources: [{"title": "guanyy07/agent-ledger", "url": "https://github.com/guanyy07/agent-ledger"}]
---
<p lang="zh-CN">Agent 走错路径时，先找到两次运行从哪里开始分叉，可能比逐条翻查工具调用更省力。guanyy07 的开源项目 <a href="https://github.com/guanyy07/agent-ledger">agent-ledger</a> 在 README 中称，它能比较两条执行轨迹并定位第一个分叉点，同时把 LLM 和 MCP 调用事件追加到本机的哈希链账本中。</p>

<p lang="en">When an agent takes a wrong turn, finding where two runs first diverged can be a useful starting point for debugging. In the README for <a href="https://github.com/guanyy07/agent-ledger">agent-ledger</a>, author guanyy07 says the open-source project compares execution trajectories to locate their first fork point and appends LLM and MCP call events to a local hash-chained ledger.</p>

<p lang="zh-CN">项目还描述了从检查点分叉、使用冻结的工具进行回放，以及在恢复运行时避免重新执行写入操作。冻结工具回放适合用记录下来的工具结果复查执行过程；它不能证明外部系统现在仍会返回相同结果。这些能力来自项目文档描述，尚无本批提供的运行验证；项目采用 MIT 许可。</p>

<p lang="en">The project also describes forking from checkpoints, replaying with frozen tools, and resuming without re-executing writes. Replay with recorded tool results can help inspect a past execution, but it cannot establish that an external system would return the same result today. These capabilities are described in the project documentation; no execution test was provided for this article. The project is MIT-licensed.</p>
