---
category: "open-source"
summaryEn: "Atropos Nightshift checks whether quotations are verbatim, but leaves their interpretation to another call to the same model. Its documentation shows why a citation is a starting point for review."
summaryZh: "Atropos Nightshift 能检查引用是否逐字一致，但对引用含义的审查仍由同一模型完成。项目说明揭示了附上出处与核实结论之间的差距。"
tags: ["ai-research", "citations", "atropos-nightshift"]
titleEn: "A verified quote is not a verified conclusion"
titleZh: "引用逐字无误，也不代表结论可靠"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-15T02:00:46+08:00"
sources: [{"title": "atroposhu/atropos-nightshift", "url": "https://github.com/atroposhu/atropos-nightshift"}]
---
<p lang="zh-CN">让 AI 整夜整理公司资料时，一条引用即使逐字无误，也可能支撑不了旁边的结论。开源项目 <a href="https://github.com/atroposhu/atropos-nightshift">Atropos Nightshift</a> 的作者在项目说明中明确区分了这两件事：程序可以检查被引用的行是否存在、引文是否与原文一致；这行文字是否真的表达了报告所说的意思，则交给另一次 Savant 模型调用审查。</p>

<p lang="en">An AI can quote a company document word for word and still draw a conclusion the passage does not support. The authors of the open-source project <a href="https://github.com/atroposhu/atropos-nightshift">Atropos Nightshift</a> make that distinction explicit: software checks that a cited line exists and that the quotation is verbatim, while another call to the Savant model reviews whether the passage means what the report says.</p>

<p lang="zh-CN">这个项目试图通过循环研究，把资料整理成 Markdown 知识库。作者提醒，语义审查既不是独立模型的复核，也不是人工审核；在项目演示中，它认可了 238 条中的 236 条，作者将这一结果描述为审查较宽松。对读者来说，引用检查能帮忙定位原文，却不能替代对关键结论的回看和判断。以上是对项目资料的阅读，并非运行测试。</p>

<p lang="en">The project aims to build a Markdown knowledge base through repeated research. Its authors caution that the interpretation check is neither a review by an independent model nor a human review. In their demo, it upheld 236 of 238 items, a result they describe as lenient. Citation checks can help readers find the source, but consequential conclusions still need to be checked against it. This account is based on project documentation, not a test run.</p>
