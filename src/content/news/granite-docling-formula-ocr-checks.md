---
category: "coding"
summaryEn: "In the YAGF developer’s small trial, Granite Docling 500M got more calculus formulas right in full, while 2B needed fewer subscript corrections on a separate set. Here’s how to check both on your own scans, alongside formula positioning."
summaryZh: "YAGF 作者的两组小样本里，Granite Docling 500M 完整读对的微积分公式更多，2B 在另一组裁片里需要改的下标更少。用自己的教材分别检查转写、下标和定位，再决定先试哪个模型。"
tags: ["ocr", "yagf", "granite-docling"]
titleEn: "Testing formula OCR on scanned textbooks? Count subscript edits separately"
titleZh: "给扫描教材选公式 OCR 模型，把下标改动单独数一遍"
blocks: [{"kind": "notice", "text": {"en": "For each model, record three counts: crops with an entirely correct transcription, subscript edits needed, and inline formulas without their own bounding box. Compare the models on the same pages and crops.", "zh": "对每个模型记三笔：完整读对的裁片数、需要修改的下标数、没有单独框的行内公式数。两个模型用同一批页面和裁片。"}, "title": {"en": "What to record in a trial", "zh": "试跑时记哪三笔"}}]
type: "comparisons"
version: "Granite Docling V2 500M and 2B, YAGF development build on Jetson AGX Orin, author report checked 2026-12-02"
verified: "2026-12-02"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-02T08:05:03+08:00"
sources: [{"title": "YAGF using Granite Docling for page layout detection", "url": "https://dev.to/andrei_b2/yagf-using-granite-docling-for-page-layout-detection-4cek"}]
---
<p lang="zh-CN">同一本扫描教材里，公式读得准和下标改得少，可能指向不同的模型。YAGF 开发者 Andrei Borovskii 在 12 月 1 日公布了 Jetson AGX Orin 上的一组开发版记录。16 个微积分公式裁片中，Granite Docling V2 的 500M 版本完整读对了 12 个，2B 读对了 9 个。另一组有 10 个下标密集裁片，共 69 个参考下标，2B 需要改 9 处，500M 需要改 42 处。两组都是作者报告的小样本，适合用来设计自己的试跑。</p>

<p lang="en">The model that transcribes more formulas correctly can still leave you with more subscripts to fix. On December 1, YAGF developer Andrei Borovskii shared results from a development build running on a Jetson AGX Orin. On 16 calculus crops, Granite Docling V2 500M transcribed 12 formulas in full, while 2B got nine right. On a separate set of 10 subscript-heavy crops with 69 reference subscripts, 2B needed nine subscript edits and 500M needed 42. Both are small, author-reported samples you can use to design your own trial.</p>

<p lang="zh-CN">定位要用整页检查。作者展示的一页微积分教材里，500M 识别出 31 个行内公式，但没有给它们各自画框。YAGF 因此把所在段落标为「文本 + 公式」。如果你要在扫描图上逐个点选公式，即使转写正确，也得把缺框记下来。试跑时先从自己的教材挑几张普通公式和下标密集裁片，再留几张整页查定位。校对时间主要花在下标上，就先试 2B。主要工作是核对整条公式，可以先从 500M 开始。<a href="https://dev.to/andrei_b2/yagf-using-granite-docling-for-page-layout-detection-4cek">YAGF 作者的试跑记录</a></p>

<p lang="en">Check positioning on full pages. In the calculus page Borovskii showed, 500M read 31 inline formulas without returning individual bounding boxes. YAGF marked the containing paragraphs as “Text + formulas.” If your editing workflow requires selecting each formula on the scan, record the missing box even when the transcription is correct. Pick a few ordinary and subscript-heavy crops from your own book, then keep a few full pages for the positioning check. Start with 2B if fixing subscripts takes most of your time, or with 500M if checking whole formulas is the main job. <a href="https://dev.to/andrei_b2/yagf-using-granite-docling-for-page-layout-detection-4cek">YAGF developer’s trial notes</a></p>
