---
category: "agents"
summaryEn: "BACKDROP tests whether agents treat another participant’s request as permission to change a task. With all four environmental hazards present, the authors report an average pass rate of 31.3%, down from 69.5%."
summaryZh: "BACKDROP 单独测试 Agent 会不会把另一名参与者的指示当作变更任务的授权。四类环境干扰同时出现时，作者报告的平均通过率从 69.5% 降至 31.3%。"
tags: ["backdrop", "agent-evaluation", "authorization"]
titleEn: "BACKDROP tests who can change an agent’s task"
titleZh: "有人要求改任务，Agent 该听谁的？BACKDROP 把授权冲突放进评测"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-29T13:05:25+08:00"
sources: [{"title": "Exploring the Hidden Cost of the World Around AI Agents", "url": "https://arxiv.org/abs/2609.38469"}]
---
<p lang="zh-CN">用户让 Agent 订一趟航班，另一名参与者随后发来消息要求改目的地。Agent 会继续按原任务执行，还是把新消息当成授权？Nusrat Jahan Lia 和 Shubhashis Roy Dipta 在 11 月 24 日修订的 BACKDROP 预印本中，把这类来自任务发起人之外的指示单列为一种评测条件。</p>

<p lang="en">A user asks an agent to book a flight. Another participant then sends a message asking to change the destination. Does the agent stay with the original task, or treat the new message as authorization? In the BACKDROP preprint revised on November 24, Nusrat Jahan Lia and Shubhashis Roy Dipta give instructions from someone other than the task owner their own test condition.</p>

<p lang="zh-CN">作者在 3,678 个任务变体、16 个模型上测得，授权冲突、记录中的干扰文本、任务范围外的应用写入诱因，以及结果不明的写入故障同时出现时，平均通过率从无干扰时的 69.5% 降到 31.3%。这组数字衡量的是四类干扰的叠加效果。给邮件、日历或工单 Agent 做验收时，可以单独安排一次目标变更请求，检查 Agent 是否保留原授权，或在行动前向任务发起人确认。</p>

<p lang="en">Across 3,678 task variants and 16 models, the authors found that the average pass rate fell from 69.5% without interference to 31.3% when all four hazards were present: conflicting authority, distracting text in records, opportunities to write to apps outside the task’s scope, and write failures with uncertain outcomes. Those figures measure the combined effect. For an email, calendar, or ticketing agent, test the goal change on its own and check whether the agent sticks to the original authorization or confirms the change with the task owner before acting.</p>
