---
category: "models"
summaryEn: "Specialized OCR fed directly into a vision-language model produced the best translations among the tested pipelines. Retrieval and post-OCR correction lowered overall quality in the experiment."
summaryZh: "专用 OCR 直接接视觉语言模型，在这项中世纪拉丁文手稿实验中取得了最好的译文。加入检索或转录后纠错，总体质量反而下降。"
tags: ["ocr", "translation", "digital-humanities"]
titleEn: "A two-stage pipeline beat more elaborate setups for medieval Latin translation"
titleZh: "翻译中世纪拉丁文手稿，两步流程胜过更复杂的方案"
editorial: {"score": 69, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T19:15:28+08:00"
sources: [{"title": "When Simpler Is Better: Evaluating Translation Pipelines for Medieval Latin Manuscripts", "url": "https://arxiv.org/abs/2607.03836"}]
---
<p lang="zh-CN">在中世纪拉丁文手稿的翻译实验中，作者先用专用 OCR 转录，再把结果直接交给视觉语言模型。这条两步流程的总体译文质量高于研究中评估的多组件方案。加入检索增强生成或 OCR 后纠错时，总体译文质量反而下降。<a href="https://arxiv.org/abs/2607.03836">arXiv 预印本</a></p>

<p lang="en">In a medieval Latin manuscript translation experiment, the researchers transcribed the pages with specialized OCR and passed the result directly to a vision-language model. That two-stage pipeline delivered better overall translation quality than the more elaborate pipelines they evaluated. Adding retrieval-augmented generation or post-OCR correction lowered overall translation quality. <a href="https://arxiv.org/abs/2607.03836">arXiv preprint</a></p>

<p lang="zh-CN">在 CATMuS 拉丁文数据上，专用 OCR 的字符错误率最低约为通用视觉语言模型的 23%。论文还介绍了 1,383 行图像、转录与专家译文逐行对齐的数据。处理类似馆藏时，可以先用人工对齐样本分别检查读字和翻译，再逐项加入检索或纠错，观察改动落在哪一环。</p>

<p lang="en">On the CATMuS Latin data, specialized OCR achieved a character error rate as low as about 23% of that of general-purpose vision-language models. The paper also introduces 1,383 manuscript image lines aligned with transcriptions and expert translations. For similar collections, use aligned samples to evaluate transcription and translation separately, then add retrieval or correction one at a time to see which stage changes.</p>
