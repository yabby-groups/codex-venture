---
category: "models"
summaryEn: "A two-stage study uses 64 visual tokens per table to select relevant tables, then reads those tables at full resolution. On long financial documents, it used 41% fewer tokens and gained five accuracy points over a full-resolution single pass."
summaryZh: "论文用每表 64 个视觉 token 筛选相关表格，再以原尺寸作答。在长篇财务文档实验中，相比一次读取原尺寸表格，总 token 少用 41%，准确率提高 5 个百分点。"
tags: ["vision-language-models", "document-qa", "token-efficiency"]
titleEn: "In a document QA study, 64 visual tokens per table were enough to pick which tables to read"
titleZh: "多表文档问答可先用每表 64 个视觉 token 选表"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-29T12:05:13+08:00"
sources: [{"title": "A Table Is Worth 64 Tokens: Pixel-level Compression for Multi-Table Document Question Answering", "url": "https://arxiv.org/abs/2608.26949"}]
---
<p lang="zh-CN">在 11 月 24 日修订的 arXiv 预印本 v2 中，Iñigo Alonso 和 Mirella Lapata 用每张表仅占 64 个视觉 token 的预览图，让模型先判断哪些表与问题相关，再用入选表格的原尺寸图像作答。这个两阶段方法无需额外训练。在作者的长篇财务文档实验里，相比一步读取原尺寸表格的方法，它少用 41% 的 token，准确率提高 5 个百分点。相比实验中最省 token 的压缩配置，它又少用 21% 的 token，准确率持平。<a href="https://arxiv.org/abs/2608.26949">论文原文</a></p>

<p lang="en">In the second version of their arXiv preprint, revised November 24, Iñigo Alonso and Mirella Lapata give a model previews that cost just 64 visual tokens per table to identify which tables matter. The model then answers using full-resolution images of the selected tables. The two-stage method requires no additional training. On long financial documents, the authors report 41% fewer tokens and a five-percentage-point accuracy gain over answering in one pass with full-resolution tables. It also used 21% fewer tokens than their most token-efficient compressed configuration at the same accuracy. <a href="https://arxiv.org/abs/2608.26949">Original paper</a></p>

<p lang="zh-CN">作者在两个基准上比较了七个视觉语言模型和五档视觉 token 预算。缩图过度时，模型会花更多 token 推理，准确率却没有恢复，抵消了部分输入端的节省。给自己的多表文档做对照时，可以同时记录相关表格的召回率、最终答题准确率和两阶段的总 token 消耗。第一步漏掉的表，第二步就读不到。</p>

<p lang="en">The authors evaluated seven vision-language models across two benchmarks and five visual-token budgets. Aggressive downscaling led models to spend more tokens reasoning without regaining accuracy, eroding the input savings. A comparison on your own multi-table documents can track relevant-table recall, final answer accuracy, and total tokens across both stages. Any table missed in the first pass is unavailable in the second.</p>
