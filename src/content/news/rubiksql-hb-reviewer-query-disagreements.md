---
category: "agents"
summaryEn: "RubikSQL-HB gives its reviewer access to business definitions and reference queries. The full pipeline scored 75.2% on BIRD Mini-Dev, compared with 70.4% for voting by execution result."
summaryZh: "RubikSQL-HB 允许复核器查业务定义和参考查询。在 BIRD Mini-Dev 上，完整流程得分为 75.2%，按执行结果投票为 70.4%。"
tags: ["text-to-sql", "databases", "evaluation"]
titleEn: "When SQL candidates disagree, RubikSQL-HB lets the reviewer investigate"
titleZh: "SQL 候选结果有分歧，RubikSQL-HB 让复核器继续查库"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T07:45:29+08:00"
sources: [{"title": "RubikSQL-HB: Agentic Text-to-SQL with Knowledge in the Loop", "url": "https://arxiv.org/abs/2611.32772"}]
---
<p lang="zh-CN">一条 SQL 能执行，仍可能用错业务口径。RubikSQL-HB 让生成候选的 Agent 和下游复核器共用一套可查询的数据库资料，里面有业务定义、字段实值和参考查询。查找参考示例分两步：先找到相近的问题，再按需展开对应的 SQL。候选结果有分歧时，复核器可以继续查询和修订。</p>

<p lang="en">A SQL query can run successfully and still apply the wrong business definition. RubikSQL-HB gives both the agents drafting queries and the downstream reviewer access to a workspace with business definitions, values stored in the database, and reference queries. They can first find a similar question and then open its SQL as needed. When candidates disagree, the reviewer can investigate further and revise a query.</p>

<p lang="zh-CN">作者在 500 道 BIRD Mini-Dev 题上报告，完整流程的执行准确率为 75.2%，直接取首个候选为 71.2%，按执行结果多数投票为 70.4%。这 4.8 个百分点是完整流程相对多数投票的差距。团队若在比较自己的复核策略，可以保留同一批候选，对照按结果投票和允许复核器查证、修订的两种做法。</p>

<p lang="en">Across 500 BIRD Mini-Dev questions, the authors report 75.2% execution accuracy for the full pipeline, 71.2% for taking the first candidate, and 70.4% for majority voting by execution result. The full pipeline led majority voting by 4.8 percentage points. Teams comparing adjudication strategies can hold their candidate queries fixed and test how voting fares against letting a reviewer investigate and revise them.</p>
