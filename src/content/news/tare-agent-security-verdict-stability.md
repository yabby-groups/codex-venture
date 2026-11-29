---
category: "agents"
summaryEn: "TARE’s authors found that changing a hash seed shifted aggregate attack success by at most five percentage points, even as up to 17% of individual verdicts changed. Both measures matter when reading a close ranking."
summaryZh: "TARE 作者发现，改变哈希种子后，汇总攻击成功率最多变动 5 个百分点，逐条判定却最多变了 17%。解读分差很小的榜单时，两项数据都值得看。"
tags: ["tare", "agent-evaluation", "llm-judges"]
titleEn: "An agent security score barely moved while up to 17% of verdicts changed"
titleZh: "Agent 安全评测总分只动了几分，逐条判定最多变了 17%"
editorial: {"score": 89, "tier": "featured", "audience": "core"}
published: "2026-11-29T20:04:34+08:00"
sources: [{"title": "Attributing Security Outcomes in LLM-Agent Evaluations: The Role of Content-Free State", "url": "https://arxiv.org/abs/2611.30259"}]
---
<p lang="zh-CN">在 11 月 24 日的 TARE 预印本记录中，作者报告，在 Agent Security Bench 上只改变 Python 哈希种子，单个 Agent 的逐条判定最多有 17% 发生变化，汇总攻击成功率最多变动 5 个百分点。固定种子时，作者测试的七个 Agent 在重复运行中各自得到相同结果。</p>

<p lang="en">In the November 24 TARE preprint record, the authors report that changing only the Python hash seed in Agent Security Bench changed up to 17% of verdicts for an individual agent, while aggregate attack success rates shifted by at most five percentage points. With the seed fixed, each of the seven agents tested produced identical results across repeat runs.</p>

<p lang="zh-CN">评分器也有类似的波动。在另一项涉及 98 个拟执行动作的测试中，作者只调整相同证据的呈现顺序，七个 LLM 裁判中有六个改过判定。用这类评测选模型或防护方案时，可以同时查看逐条判定的一致性、汇总分的波动范围和失败运行的计分方式。如果两个方案的分差落在同一方案重复评测的波动范围内，这个排名就很难单独支撑选型。</p>

<p lang="en">The judges showed similar sensitivity. In a separate test of 98 proposed actions, six of seven LLM judges changed at least some decisions when the authors reordered the same evidence. When using such evaluations to choose a model or defense, look for agreement on individual cases, variation in aggregate scores, and the scoring policy for failed runs. If the gap between two options falls within the variation seen when rerunning the same setup, the ranking alone gives little basis for choosing between them.</p>
