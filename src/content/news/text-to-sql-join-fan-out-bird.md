---
category: "coding"
summaryEn: "A preprint found inflated reference answers in BIRD. Giving agents the grain of each measure and the repetition per join key cut the share of runs with fan-out errors from 18.4% to about 13%."
summaryZh: "一项预印本发现，BIRD 的部分参考答案也在连接后算重了。告诉代理指标的粒度和每个连接键会重复几行后，扇出错误从 18.4% 的运行降到约 13%。"
tags: ["text-to-sql", "sql", "bird"]
titleEn: "AI-generated SQL can double-count totals. So can the benchmark answers"
titleZh: "AI 写的 SQL 会把订单金额算重，基准答案也会"
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-11-29T23:31:46+08:00"
sources: [{"title": "Mind the Trap As LLMs Guess the Data Model: Grain-Aware Guards Against Fan-out in Text-to-SQL and Its Benchmarks", "url": "https://arxiv.org/abs/2611.29009"}]
---
<p lang="zh-CN">一张 100 元的订单有三条明细。订单表按订单号连上明细表后，订单金额会出现三次，<code>SUM</code> 就会算出 300 元。SQL 可以顺利跑完，结果也可能看起来合理。11 月 24 日公布的一项预印本审计发现，BIRD 文本转 SQL 基准开发集中，4.2% 的题目连参考答案都受这类连接扇出错误影响。<a href="https://arxiv.org/abs/2611.29009">论文摘要</a></p>

<p lang="en">A $100 order has three line items. Join the orders table to the line-items table on the order ID and the order total appears three times, so <code>SUM</code> returns $300. The query runs, and the result can look plausible. In a preprint announced on November 24, researchers reported that this kind of join fan-out distorted the reference answers for 4.2% of questions in the BIRD text-to-SQL development set. <a href="https://arxiv.org/abs/2611.29009">Paper abstract</a></p>

<p lang="zh-CN">审查生成的汇总查询时，可以先写清金额属于订单还是明细，再数连接后每张订单占几行。比如要汇总含指定商品的订单总额，可以先把符合条件的明细收成每张订单一行，再连回订单表求和。论文作者给代理提供了类似的信息，即指标属于什么粒度、按连接键匹配会重复几行。作者报告，BIRD 上发生扇出错误的运行比例从 18.4% 降到约 13%，整体准确率的增幅较小。</p>

<p lang="en">When reviewing a generated query, first identify whether the amount belongs to an order or a line item, then count how many rows each order occupies after the join. To sum the totals of orders containing a particular product, for example, reduce the matching line items to one row per order before joining back to the orders table. The researchers gave agents similar information about the grain of each measure and how many rows each join key would produce. They reported that the share of BIRD runs with fan-out errors fell from 18.4% to about 13%, with a smaller gain in overall accuracy.</p>
