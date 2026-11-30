---
category: "agents"
summaryEn: "DiscernBench found that specialist deliberation raised the average unnecessary escalation rate from 3.79% to 28.27%. For teams that hand cases to human reviewers, that is a reason to measure unnecessary handoffs separately."
summaryZh: "DiscernBench 中，专家 Agent 会商后，平均过度升级率从 3.79% 升到 28.27%。设计人工转接流程时，值得单独统计有多少请求被多转了一手。"
tags: ["multi-agent", "evaluation", "human-review"]
titleEn: "DiscernBench found more unnecessary escalations with specialist agents"
titleZh: "DiscernBench 发现，专家 Agent 会商后更容易过度升级"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-30T15:03:01+08:00"
sources: [{"title": "DiscernBench: Evaluating Cooperative Discernment of LLM Agents in Institutional Settings", "url": "https://arxiv.org/abs/2611.28787"}]
---
<p lang="zh-CN">在 DiscernBench 评测中，单 Agent 直接判断时，平均过度升级率为 3.79%。让分工不同的专家 Agent 先讨论，再由最终答复者汇总，平均过度升级率升到 28.27%。Disha Sheshanarayana 和 Tanishka Magar 在 11 月 21 日提交的预印本中，用源自航空、执法和应急管理事件报告的场景，评估了八个大语言模型在三种配置下如何决定接受、拒绝或升级请求。</p>

<p lang="en">In DiscernBench, agents making decisions on their own escalated unnecessarily 3.79% of the time on average. When specialist agents deliberated before a final responder made the call, the average rose to 28.27%. In a preprint submitted November 21, Disha Sheshanarayana and Tanishka Magar evaluated eight language models across three configurations on whether to comply with, refuse, or escalate requests in scenarios drawn from aviation, law enforcement, and emergency management incident reports.</p>

<p lang="zh-CN">追踪专家的中间判断后，作者发现，意见不一致时，单个专家的建议有时会对最终决定产生格外大的影响，具体取决于模型和专家角色。两组比例只反映该基准里的表现。给客服或审批流程加专家角色时，可以在同一批案例上保留单 Agent 基线，单独统计本可直接处理却转给人工的请求，再抽查汇总者采纳了哪个角色的异议。</p>

<p lang="en">By tracing the specialists’ intermediate judgments, the authors found that a lone recommendation could carry disproportionate weight when specialists disagreed. That influence varied by model and specialist role. The rates describe this benchmark. For a support or approval workflow, keep a single-agent baseline on the same cases, count unnecessary handoffs to human reviewers separately, and inspect whose dissent the final responder acted on.</p>
