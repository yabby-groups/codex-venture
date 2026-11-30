---
category: "models"
summaryEn: "RouteAudit compared adaptive routing with fixed verifier subsets on GSM8K. A single fixed verifier tied the full static setup in three of four settings, giving teams a baseline to test before building a router."
summaryZh: "RouteAudit 在 GSM8K 上对比了动态路由和固定验证器组合。四组受测条件中，有三组只调用一个固定验证器就追平全量静态验证。"
tags: ["evaluation", "routing", "verification"]
titleEn: "One fixed verifier matched the full set in three of four RouteAudit settings"
titleZh: "RouteAudit 的四组测试中，有三组只用一个固定验证器就追平全量方案"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-11-30T14:06:18+08:00"
sources: [{"title": "RouteAudit: A Negative Result on Adaptive Multi-Verifier Routing under Matched Fixed-Subset Controls", "url": "https://arxiv.org/abs/2610.02808"}]
---
<p lang="zh-CN">在 GSM8K 数学题评测里，校准阶段选出的固定单次验证方案，在四组条件中的三组追平了调用全套验证器的静态方案。Miaobo Hu 等人在 11 月 22 日修订的 RouteAudit 预印本中，用 1,319 个留出请求和三个大模型验证器，在统一计价和评分规则下比较了逐题选择验证器的路由与固定子集，基线也包括零次调用。</p>

<p lang="en">On the GSM8K math benchmark, a fixed one-call verification scheme selected during calibration matched the static scheme that called every verifier in three of four settings. In the RouteAudit preprint revised on November 22, Miaobo Hu and colleagues used 1,319 held-out requests and three language-model verifiers to compare per-question routing with fixed subsets, including a zero-call baseline, under the same pricing and scoring rules.</p>

<p lang="zh-CN">在论文采用的主要价格设定下，受测路由方法相对固定基线的收益上界至多为 0.002，四组条件的主要价格比较均未得出明确结论。作者对理想路由的潜在收益估计仍留有空间。如果你在为自己的复核流程评估动态路由，可以先按同一套预算和评分规则跑零调用、固定单个验证器和固定组合，再看逐题选择能带来多少额外收益。</p>

<p lang="en">At the study’s primary price, the upper bound on the gain from the tested routing methods over fixed baselines was at most 0.002, and the comparisons at that price were inconclusive in all four settings. The authors’ estimates still leave room for gains from an ideal router. If you’re evaluating dynamic routing for your own verification pipeline, run zero-call, fixed single-verifier, and fixed combination baselines under the same budget and scoring rules before measuring what per-question selection adds.</p>
