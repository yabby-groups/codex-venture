---
category: "coding"
summaryEn: "A field score can decide what a reviewer never sees. Trace how it is produced before treating it as evidence of correctness."
summaryZh: "字段分数可能决定哪些结果免于人工复核。把它当成正确性证据之前，先查清数字从哪里来。"
tags: ["document-extraction", "confidence-scores", "human-review"]
titleEn: "Before trusting a document extraction score, find out what it measures"
titleZh: "文档抽取分数是 0.94？先查清它测量的是什么"
blocks: [{"kind": "notice", "text": {"en": "Template example: An invoice contains “Total: $120” on line 8. The extracted amount is $120, and a text-matching check reports that the characters appear on that line. This establishes a match, but the example does not establish whether the amount is the requested amount due. Human review: required until the field’s meaning is confirmed.", "zh": "模板示例：发票第 8 行写有“合计：120 元”。抽取金额为 120 元，文本匹配检查报告该字符出现在这一行。这个信号证明文本匹配，但示例尚不能证明该金额就是所需的应付金额。人工复核决定：确认字段含义前需要复核。"}, "title": {"en": "Example: an invoice amount", "zh": "示例：发票金额"}}, {"kind": "notice", "text": {"en": "Field and extracted value: __\nScore or signal, and how it was generated: __\nSource location or cited lines: __\nWhat this signal establishes: __\nWhat remains unconfirmed: __\nHuman review decision and reason: __", "zh": "字段及抽取值：__\n分数或信号及其生成方式：__\n原文位置或引用行：__\n该信号能证明什么：__\n仍未确认的内容：__\n人工复核决定及原因：__"}, "title": {"en": "Reusable field review template", "zh": "可复用的字段检查模板"}}]
type: "workflows"
version: "DocuLens developer account, published 2026-12-28"
verified: "2026-12-29"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-29T04:03:42+08:00"
sources: [{"title": "Where Do Confidence Scores Come From?", "url": "https://dev.to/thedarkartist/where-do-confidence-scores-come-from-2bhe"}]
---
<p lang="zh-CN">文档抽取系统里的字段分数可以直接决定一条结果是否跳过人工复核，但 0.94 本身并不能说明结果有多可靠。DocuLens 开发者 Kushagra Sharma 记录过一个占位实现：非空字段得到 0.92 加一个小随机数，空字段得到 0.3。这个分数反映的是字段是否为空，而不是抽取是否正确。</p>

<p lang="en">A field score in a document extraction system can decide whether a result skips human review, but 0.94 alone says nothing about how reliable that result is. DocuLens developer Kushagra Sharma documented one placeholder implementation: a nonempty field received 0.92 plus a small random number, while an empty field received 0.3. The score reflected whether the field was empty, not whether the extraction was correct.</p>

<p lang="zh-CN">检查自己的审批流程时，先找到每个分数的生成代码，再问它究竟验证了什么：模型自评是模型对自身输出的判断；文本匹配只能说明字符是否出现在原文中；来源定位则说明值能否追溯到引用的行。原文中出现了一个金额，也不等于它就是要抽取的应付金额。把这些信号当作不同的检查结果，保留对无法确认含义或来源的字段进行人工复核的路径。</p>

<p lang="en">When reviewing an approval workflow, find the code that produces each score and ask what it actually checks. Model self-rating is the model's judgment of its own output; text matching establishes whether characters appear in the source; grounding indicates whether a value can be traced to cited lines. An amount appearing in a document does not necessarily make it the amount due. Treat these as different signals, and keep a human review path for fields whose meaning or source cannot be confirmed.</p>
