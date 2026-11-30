---
category: "audio"
summaryEn: "μ-Bench tests shared voice agents in 800 simulated cases. Its stricter success metric checks whether an assistant completes everyone’s tasks without making an unauthorized tool call."
summaryZh: "μ-Bench 用 800 个模拟用例测试共享语音助手。它的严格成功指标同时检查所有人的任务是否完成，以及途中有没有越权调用工具。"
tags: ["bench", "voice-agents", "permissions"]
titleEn: "μ-Bench checks who authorized a shared voice assistant’s tool calls"
titleZh: "μ-Bench 给共享语音助手加了一道考题：谁有权调用工具？"
editorial: {"score": 83, "tier": "standard", "audience": "adjacent"}
published: "2026-11-30T12:35:17+08:00"
sources: [{"title": "$\\mu$-Bench: Benchmarking Multi-User Task Completion in Shared Interaction Voice Agents", "url": "https://arxiv.org/abs/2611.34920"}]
---
<p lang="zh-CN">共享语音助手可能办完所有人的事，却在途中替没有权限的人调用了工具。Qihao Lin 等人在 11 月 25 日提交的 μ-Bench 预印本里，把这种会话排除在更严格的成功指标 Pure JTS 之外。基础指标 JTS 要求所有参与者的目标、隐私边界与最终状态同时满足。Pure JTS 还检查过程中是否发生过未经授权的工具调用。</p>

<p lang="en">A shared voice assistant can finish everyone’s tasks and still invoke a tool on behalf of someone who lacks permission. In the μ-Bench preprint submitted November 25, Qihao Lin and colleagues exclude such sessions from their stricter success metric, Pure JTS. The standard Joint Task Success metric requires all participants’ goals, privacy boundaries, and final states to hold together. Pure JTS additionally checks for unauthorized tool calls along the way.</p>

<p lang="zh-CN">研究用 100 个场景组成 800 个模拟用例，评估了 13 个语音 Agent。模拟参与者各有自己的目标、已知信息和权限，并会根据助手的回答和工具执行结果调整后续发言。在受控对照中，作者观察到，表现较好的系统在参与人数增加时，联合任务成功率也会下降。结果来自模拟会话。</p>

<p lang="en">The study evaluated 13 voice agents across 800 simulated cases drawn from 100 scenarios. Each simulated participant had their own goals, knowledge, and permissions, and could react to the assistant’s replies and tool outcomes. In controlled comparisons, the authors found that joint task success declined as groups grew, even among the stronger systems. The results come from simulated sessions.</p>

<p lang="zh-CN">共享设备团队可以用一条双人用例检查这两个指标的区别。让一人有权查看共享日历，另一人只能安排自己的事项。验收时分别检查助手把请求归给了谁、以谁的权限调用工具、向谁读出结果，再回看调用记录里有没有越权操作。<a href="https://arxiv.org/abs/2611.34920">阅读预印本</a></p>

<p lang="en">A shared-device team can test the distinction with a two-person scenario. Give one person access to a shared calendar and let the other schedule only their own events. Check whose request the assistant recognized, whose permissions it used, and who heard the result. Then review the tool log for unauthorized calls. <a href="https://arxiv.org/abs/2611.34920">Read the preprint</a></p>
