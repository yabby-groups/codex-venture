---
category: "agents"
summaryEn: "The authors of IDP AutoOpt found expert-written guidance more helpful than raw source access and report higher accuracy at lower per-page cost on one extraction benchmark."
summaryZh: "IDP AutoOpt 的作者发现，专家写的领域说明比直接开放源码更有助于调优，并在一项抽取基准中报告了更高准确率和更低单页成本。"
tags: ["document-processing", "ocr", "agents"]
titleEn: "Expert-written guidance helped a document tuning agent more than raw source access"
titleZh: "调优文档抽取时，行家写的排错说明比开放源码更管用"
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-11-30T12:46:20+08:00"
sources: [{"title": "IDP AutoOpt: Agent-Driven Optimization of Document Processing Pipeline Configurations", "url": "https://arxiv.org/abs/2607.26075"}]
---
<p lang="zh-CN">IDP AutoOpt 用一小批标注文档给抽取配置打分，找出出错的字段，再修改提示词、模型、OCR 设置或 schema，重新评分。David Kaleko、Sergey Ivanov 和 Md Mofijul Islam 报告，行家编写的领域 Skills 比直接开放源码更能帮助 Agent 调优，未加组织的源码有时反而拖累表现。<a href="https://arxiv.org/abs/2607.26075">arXiv 预印本</a></p>

<p lang="en">IDP AutoOpt scores a document extraction configuration on a small labeled set, identifies fields with errors, then changes prompts, models, OCR settings, or schemas and runs the evaluation again. David Kaleko, Sergey Ivanov, and Md Mofijul Islam report that domain skills written by experts helped their tuning agent more than raw source access, which sometimes hurt performance. <a href="https://arxiv.org/abs/2607.26075">arXiv preprint</a></p>

<p lang="zh-CN">在 2026 年 11 月 23 日修订的预印本 v3 中，作者报告，在一项抽取基准上，Agent 调优配置的准确率为 90.2%，人工专家配置为 81.6%。在同一基准上，Agent 调优配置的单页成本约为人工专家配置的 22%。维护票据或表单抽取时，可以从一个常出错的字段开始，把判断依据和允许调整的选项写清楚，再用逐字段评分检验改动。</p>

<p lang="en">In v3 of the preprint, revised November 23, 2026, the authors report 90.2% accuracy on one extraction benchmark versus 81.6% for the human expert configuration. On that benchmark, the agent-tuned configuration cost about 22% as much per page as the human expert configuration. For a receipt or form extraction pipeline, a small test is to pick one frequently missed field, write down how to judge it and which settings can change, and evaluate edits with field-level scores.</p>
