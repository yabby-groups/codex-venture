---
category: "agents"
summaryEn: "The Scrub Data preprint describes a framework that rebuilds dataset versions from recorded transformations. The same rule can make agent-edited CSVs easier to audit one change at a time."
summaryZh: "Scrub Data 预印本介绍了一套通过重放转换来重建数据版本的框架。同样的规则也能用于普通 CSV 清洗，让接手人逐步核查 Agent 的改动。"
tags: ["data-curation", "coding-agents", "data-provenance"]
titleEn: "Scrub Data makes each agent edit a step you can rerun"
titleZh: "Scrub Data 把 Agent 的每次数据修改变成可重跑的步骤"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-11-29T16:32:12+08:00"
sources: [{"title": "Scrub Data: A Framework for Reproducible Data Curation with AI Coding Agents", "url": "https://arxiv.org/abs/2611.28003"}]
---
<p lang="zh-CN">Scrub Data 给编程 Agent 整理数据加了一条约束：每次修改都要写成可独立执行的转换。11 月 24 日公告的 arXiv 预印本介绍了这套交互式网页框架。按作者描述，数据溯源图会记录每步更新和对应版本，需要回到某个版本时，可以从原始数据依次重放保存的转换。 <a href="https://arxiv.org/abs/2611.28003">Scrub Data 预印本</a></p>

<p lang="en">Scrub Data gives coding agents one rule for editing datasets: express each change as a self-contained transformation that can be run on its own. An arXiv preprint announced on November 24 describes the interactive web framework. According to the authors, a provenance graph records and versions each update so a specific dataset version can be rebuilt by replaying the saved transformations from the raw data. <a href="https://arxiv.org/abs/2611.28003">Scrub Data preprint</a></p>

<p lang="zh-CN">整理 CSV 时，可以把这条约束直接写进 Agent 的任务说明。保留原始文件，把去重、合并和字段修正拆成单独保存的转换，并标明每一步的输入和输出。复核时逐步比较行数和主键的唯一性，就能定位哪一步删了行，或哪次合并产生了重复键。转换能重跑之后，仍可逐步核对它是否符合业务规则。</p>

<p lang="en">For a CSV cleanup, put that rule in the agent’s task instructions. Keep the raw files and save deduplication, joins, and field corrections as separate transformations with explicit inputs and outputs. During review, check row counts and key uniqueness after each step to see where rows disappeared or a join introduced duplicate keys. With each transformation available to rerun, you can also check it against the intended business rules.</p>
