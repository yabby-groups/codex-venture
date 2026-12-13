---
category: "agents"
summaryEn: "Use a simulated refund workflow to review which agent actions can be undone, which can wait, and what an operator needs when undo fails."
summaryZh: "从一个模拟退款流程出发，盘点 Agent 的写操作：哪些能撤回，哪些可以晚点做，撤回失败后又该给接手的人留什么记录。"
tags: ["agent-tools", "compensation", "failure-recovery"]
titleEn: "When an agent stops halfway, which actions can you undo?"
titleZh: "Agent 做到一半失败，哪些写操作还能撤回？"
type: "workflows"
version: "PENELOPE LOOM research prototype, December 2026 author report"
verified: "2026-12-14"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-14T04:02:41+08:00"
sources: [{"title": "Your AI Agent Can Send the Refund. Can It Unsend It?", "url": "https://dev.to/harshit3355/your-ai-agent-can-send-the-refund-can-it-unsend-it-adm"}]
---
<p lang="zh-CN">Agent 退错了款，即使在最后一步发现错误，钱也已经退了。Harshit Nagila 在 PENELOPE LOOM 的模拟例子里用这件事说明，停掉计划只能阻止后续操作。这个研究原型按能否撤回对工具调用分类，把不可撤回的操作推迟到计划成功后执行。如果计划失败，它会对已完成且可撤回的操作按逆序执行补偿，也就是通过另一项操作抵消原来的影响。<a href="https://dev.to/harshit3355/your-ai-agent-can-send-the-refund-can-it-unsend-it-adm">Nagila 的原文</a></p>

<p lang="en">An agent that refunds the wrong customer can catch the mistake at its final check, after the money has already moved. Harshit Nagila uses that example in PENELOPE LOOM to show what survives when a plan stops. The research prototype classifies tool calls by whether their effects can be undone and holds irreversible actions until the plan succeeds. If the plan fails, it compensates for completed reversible actions in reverse order, using a follow-up operation to offset each original effect. <a href="https://dev.to/harshit3355/your-ai-agent-can-send-the-refund-can-it-unsend-it-adm">Nagila’s write-up</a></p>

<p lang="zh-CN">Nagila 报告，在 252 次人为注入故障的模拟运行中，无残留的比例从无拦截机制时的 31.0% 升到 85.3%。补偿操作本身失败时，只有 21.9% 的运行最终无残留。这些数字来自作者的模拟环境。做设计评审时，可以把「补偿失败后怎么接手」和「有没有补偿动作」当成两个问题来检查。</p>

<p lang="en">Nagila reports that across 252 synthetic runs with injected faults, the share that ended clean rose from 31.0% without the gate to 85.3%. When a compensating operation itself failed, just 21.9% ended clean. Those figures come from the author’s simulated environment. In a design review, check both whether each action has a compensating operation and how someone can take over if that operation fails.</p>

<p lang="zh-CN">从一张写操作清单开始。对每个工具记下它会改什么、服务是否支持补偿，以及补偿需要用到哪个外部操作 ID。再标出可以等前置检查通过才执行的动作，例如发送邮件。对补偿失败的项，保留原操作 ID、已确认发生的变更和补偿失败的状态，让接手的人能先核对现状，再决定要不要重试。</p>

<p lang="en">Start with an inventory of write operations. For each tool, record what it changes, whether the service supports a compensating action, and which external operation ID that action needs. Mark steps that can wait until earlier checks pass, such as sending an email. When compensation fails, retain the original operation ID, the confirmed change, and the failed compensation status so the person taking over can check what already happened before deciding whether to retry.</p>
