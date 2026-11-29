---
category: "agents"
summaryEn: "DoppelVet tests proposed persistent updates with paired replays from the same state. In the authors’ Grid benchmark, fewer trajectories degraded over ten rounds of self-updates."
summaryZh: "DoppelVet 用同起点的配对回放检查拟持久化的更新。作者报告，在自建的 Grid 基准上，十代自更新中出现退化的轨迹更少。"
tags: ["agent-memory", "verification", "evaluation"]
titleEn: "DoppelVet replays agent memory updates before saving them"
titleZh: "DoppelVet 在写入 Agent 记忆前先回放行为"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-11-29T16:15:53+08:00"
sources: [{"title": "DoppelVet: Comparative Safety Verification for Self-Evolving Agents", "url": "https://arxiv.org/abs/2611.29306"}]
---
<p lang="zh-CN">两条拟写入 Agent 长期记忆的规则，可以给审批器提供相同的判断信号，却让 Agent 在后续任务中做出相反的决定。DoppelVet 预印本提出在写入前构造一条与现有审核信号匹配的替代更新，从同一状态分别回放两条更新，并交换展示顺序比较行为。<a href="https://arxiv.org/abs/2611.29306">论文记录</a></p>

<p lang="en">Two proposed rules for an agent’s long-term memory can look identical to its verifier and still lead to opposite decisions later. The DoppelVet preprint proposes constructing an alternative update that matches the existing verifier’s signals, replaying both updates from the same state, and comparing the resulting behavior in both presentation orders before saving the candidate. <a href="https://arxiv.org/abs/2611.29306">Paper record</a></p>

<p lang="zh-CN">在作者自建的 DoppelVet-Grid 上，经过十代自更新，曾出现退化的轨迹占比从 30.39% 降到 0.43%。这个数字来自 Grid 实验。给会自动保存用户反馈的 Agent 做回归测试时，可以从同一状态出发，分别写入两条审批结果相同的候选规则，再用同一个后续请求检查它们是否改变了决策。</p>

<p lang="en">In the authors’ DoppelVet-Grid experiment, the share of trajectories that degraded at any point over ten generations of self-updates fell from 30.39% to 0.43%. For a regression test in an agent that saves user feedback automatically, start both runs from the same state, give each a different rule that received the same approval outcome, and use the same follow-up request to check whether the decisions diverge.</p>
