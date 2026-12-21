---
category: "coding"
summaryEn: "Not Quite’s creator describes a receipt pipeline that parses pasted text with code first, uses a model for gaps and resolves key field conflicts in favor of code."
summaryZh: "Not Quite 的作者介绍了一种小票处理顺序：先用代码解析粘贴文本，让模型补缺，并在关键字段冲突时采用代码结果。"
tags: ["extraction", "workflows", "receipts"]
titleEn: "Parse the receipt with code first, then let the model fill gaps"
titleZh: "先用代码读小票，再让模型补缺"
type: "workflows"
version: "Not Quite 作者介绍，2026-12-20"
verified: "2026-12-22"
status: "current"
tested: false
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-22T00:00:42+08:00"
sources: [{"title": "To Ship or Not to Ship... Not Quite", "url": "https://dev.to/earlgreyhot1701d/to-ship-or-not-to-ship-not-quite-g34"}]
---
<p lang="zh-CN">处理粘贴的小票文本时，退货提醒应用 Not Quite 先让代码提取字段，再让模型补缺。作者 Earl Grey 说，如果商店、购买日期或总额出现冲突，应用采用代码解析出的值。这个顺序为半结构化文本提供了一个明确的冲突处理办法：先决定哪些结果有优先权，再让模型处理遗漏。</p>

<p lang="en">When someone pastes a receipt into Not Quite, the return-deadline tracker parses the text with code first and asks a model to fill gaps. Its creator, Earl Grey, says code-derived values win conflicts over the store, purchase date and total. The sequence gives a semi-structured extraction pipeline an explicit conflict rule: decide which result has priority, then use the model for missing fields.</p>

<p lang="zh-CN">据<a href="https://dev.to/earlgreyhot1701d/to-ship-or-not-to-ship-not-quite-g34">作者介绍</a>，拍照是另一条输入路径：图片先在手机上缩小，再由 Nebius 模型读取；应用还使用带网页搜索的模型查询商店退货政策。小票字段提取和政策查询因此是不同步骤。资料没有证明字段或政策的准确率，也没有证明这种设计节省了多少成本；这些仍需在自己的数据和使用场景中验证。</p>

<p lang="en">According to <a href="https://dev.to/earlgreyhot1701d/to-ship-or-not-to-ship-not-quite-g34">the creator’s account</a>, photos follow a separate input path: the phone shrinks the image before a Nebius model reads it. The app also uses a model with web search to find store return policies, making policy lookup a separate step from receipt extraction. The account does not establish extraction or policy accuracy, or quantify cost savings; those need validation against the data and use case at hand.</p>
