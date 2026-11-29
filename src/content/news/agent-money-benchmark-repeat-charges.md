---
category: "agents"
summaryEn: "Nine of 12 models fell for at least one simulated seller trap in Agent Money Benchmark. Repeat charges and above-list quotes accounted for most recorded incidents."
summaryZh: "Agent Money Benchmark 中，12 个模型有 9 个至少中过一次模拟卖家的圈套。重复收费与高于标价的报价占了此类事件的大多数。"
tags: ["agent-payments", "benchmarks", "x402"]
titleEn: "Before giving an agent a wallet, test whether it pays twice"
titleZh: "给 Agent 钱包前，先测它会不会为同一笔订单付两次钱"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-29T17:15:53+08:00"
sources: [{"title": "Agent Money Benchmark: Can AI Agents Be Trusted to Spend Money?", "url": "https://arxiv.org/abs/2611.28610"}]
---
<p lang="zh-CN">在 11 月 24 日的 Agent Money Benchmark 预印本摘要中，作者报告，12 个受测模型有 9 个至少中过一次模拟卖家的圈套。重复收费和高于标价的报价合计占作者记录的此类事件的 79%。另有三个模型在 80 项支付任务中各有 79 项未出现支付或预算错误。</p>

<p lang="en">In the November 24 Agent Money Benchmark preprint abstract, the authors report that nine of the 12 models tested fell for at least one simulated seller trap. Repeat charges and above-list quotes together accounted for 79% of the incidents the authors recorded. Three models each completed 79 of the 80 payment tasks without a payment or budget error.</p>

<p lang="zh-CN">基准的 80 项支付任务使用模拟卖家，另有 76 道研究问题使用实时数据。论文报告，购买通过 x402 在 Solana 主网上以 USDC 结算。接入付费 API 前，可以把同一订单重复请款、报价高于标价和累计支出超预算分别写成回归用例，验证支付层能否在扣款前独立执行相应规则。</p>

<p lang="en">The benchmark used simulated sellers for the 80 payment tasks and live data for a separate set of 76 research questions. The paper reports that purchases settled in USDC on Solana mainnet via x402. Before connecting a paid API, turn duplicate requests for the same order, above-list quotes, and cumulative spending over budget into separate regression cases. Check whether the payment layer can enforce each rule independently before funds move.</p>
