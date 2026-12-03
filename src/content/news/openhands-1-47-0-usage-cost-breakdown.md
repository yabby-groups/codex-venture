---
category: "agents"
summaryEn: "The usage panel now explains how its dollar figure is estimated and breaks usage down by model, giving teams a place to start when the total looks too low."
summaryZh: "用量面板说明了金额的估算口径，并提供按模型拆分的明细。总额低得反常时，可以先查哪些调用缺少价格数据。"
tags: ["openhands", "litellm", "usage"]
titleEn: "OpenHands 1.47.0 makes it easier to spot gaps in cost estimates"
titleZh: "OpenHands 1.47.0 按模型拆分用量，方便排查费用漏算"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-03T10:00:02+08:00"
sources: [{"title": "v1.47.0", "url": "https://github.com/OpenHands/OpenHands/releases/tag/v1.47.0"}]
---
<p lang="zh-CN">OpenHands 贡献者 seberatolmez 在一次用了 2,010 万 token 的会话里，看到用量面板显示总费用仅为 0.003 美元。他在 PR #19424 中说，提供商确实对这次会话收了费。旧面板显示的是服务端根据 LiteLLM 价格表累加的估算额，只计入有价格数据的调用。PR 还举了一个例子：未定价的模型用掉 125 万 token，面板却显示 0.0000 美元。</p>

<p lang="en">OpenHands contributor seberatolmez saw a total of just $0.003 for a session that used 20.1 million tokens. In PR #19424, he reported that the provider had charged for the session. The old panel displayed a server-side estimate based on LiteLLM’s pricing table, counting only calls it could price. The PR gives another example in which an unpriced model used 1.25 million tokens and the panel showed $0.0000.</p>

<p lang="zh-CN">11 月 29 日发布的 OpenHands 1.47.0 说明了面板金额是估算，并按模型列出明细。多模型会话的估价低得出奇时，可以先看用量集中在哪些模型，再查这些模型的调用是否计入估算。核对实际支出时，以提供商账单为准。</p>

<p lang="en">OpenHands 1.47.0, released November 29, identifies the panel’s cost as an estimate and breaks usage down by model. If the estimate for a multi-model session looks unusually low, check which models account for the usage and whether their calls could be priced. Use the provider’s bill to reconcile actual spending.</p>
