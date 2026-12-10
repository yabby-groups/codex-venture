---
category: "agents"
summaryEn: "The pg-diag-mcp authors report lower cost and fewer steps in their PostgreSQL benchmark, with no significant gain in first-attempt success."
summaryZh: "pg-diag-mcp 的项目方报告称，封装工具在其 PostgreSQL 基准里减少了步骤和成本，但一次成功率未见显著提升。"
tags: ["postgresql", "mcp", "benchmarks"]
titleEn: "Specialized slow-query tools cut costs in one benchmark, with no significant accuracy gain"
titleZh: "一项慢 SQL 基准里，封装诊断工具省了步骤和成本，一次成功率未显著提高"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-11T00:00:53+08:00"
sources: [{"title": "yyyyyyyc123/pg-diag-mcp", "url": "https://github.com/yyyyyyyc123/pg-diag-mcp"}]
---
<p lang="zh-CN">pg-diag-mcp 项目方在一项预注册基准中，让模型分别使用封装好的 PostgreSQL 慢查询诊断工具和直接执行 SQL 的接口。按作者报告，封装工具减少了诊断步骤和成本，但对受测模型的一次成功率（pass@1）均未带来显著提升。两种成本较低的配置使用直接执行 SQL 的接口时得分更高。</p>

<p lang="en">In a preregistered benchmark, the pg-diag-mcp authors gave models either purpose-built tools for diagnosing slow PostgreSQL queries or an interface for running raw SQL. They report that the specialized tools cut steps and cost, with no statistically significant improvement in first-attempt success, or pass@1, for any model tested. The raw SQL interface scored higher in two lower-cost configurations.</p>

<p lang="zh-CN">项目将这套服务标为研究原型，并提供了无需数据库或 API 密钥的诊断记录回放。评估自家接口时，可以先从回放看工具把哪些操作合并了，再用自己的慢查询样本分别记下首轮成功率和成本。这里引用的是项目方的基准结果，未复跑。<a href="https://github.com/yyyyyyyc123/pg-diag-mcp">pg-diag-mcp 仓库</a></p>

<p lang="en">The server is a research prototype, and the project offers recorded diagnoses you can replay without a database or API key. If you’re designing a similar interface, start by looking at which operations the tools bundle together. Then measure first-attempt success and cost separately on your own slow queries. The results here come from the project authors, and we did not rerun the benchmark. <a href="https://github.com/yyyyyyyc123/pg-diag-mcp">pg-diag-mcp repository</a></p>
