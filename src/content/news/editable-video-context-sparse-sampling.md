---
category: "models"
summaryEn: "In preliminary tests with Qwen2.5-VL-7B, cache reuse sped up context rebuilding. Denser sampling improved answers when the researchers supplied the answer segment."
summaryZh: "Qwen2.5-VL-7B 的初步实验显示，缓存复用能加快上下文重建。研究者给出答案所在片段时，加密抽帧能提高问答准确率。"
tags: ["video-understanding", "kv-cache", "long-context"]
titleEn: "Denser video sampling helped when the answer segment was known"
titleZh: "长视频问答先要找对片段，四倍帧率才帮得上忙"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-11-29T06:16:09+08:00"
sources: [{"title": "Editable Video Context: Mid-Context KV-Cache Reuse for Context-Managing Video LLMs", "url": "https://arxiv.org/abs/2611.18718"}]
---
<p lang="zh-CN">用四倍帧率重读长视频的一小段，可以提高问答准确率，前提是选中了含有答案的片段。《Editable Video Context》的作者在 Qwen2.5-VL-7B 上用公版电影构造找线索题。初步实验中，已知答案所在片段时，加密抽帧带来了准确率提升。让模型从稀疏抽帧中自行选段时，准确率没有提高，模型很少选中那些关键线索没出现在首轮抽样里的片段。</p>

<p lang="en">Revisiting a short stretch of a long video at four times the frame rate can improve question answering when the stretch contains the answer. The authors of <em>Editable Video Context</em> tested Qwen2.5-VL-7B on questions constructed around clues in public-domain films. In the preliminary experiments, denser sampling improved accuracy when the answer segment was known. Accuracy stayed flat when the model chose segments from a sparse first pass. It rarely picked out segments whose key clue was absent from that sample.</p>

<p lang="zh-CN">作者还在重建上下文时复用保留片段的 KV 缓存和视觉编码结果。与完整重算相比，他们报告预填充处理的 token 更少，端到端重建延迟也更低。开发者可以用同一组题比较人工标段和模型选段。如果只有人工标段带来提升，优先检查首轮抽帧有没有保留足够的定位线索。<a href="https://arxiv.org/abs/2611.18718">arXiv 预印本</a></p>

<p lang="en">The authors also reused KV cache entries and vision encoder outputs for retained segments while rebuilding the context. They reported fewer prefill tokens and lower end-to-end rebuild latency than with full recomputation. To diagnose your own pipeline, try the same questions with human-labeled segments and model-selected segments. If gains appear only with human labels, check whether the first pass preserved enough evidence to locate the answer. <a href="https://arxiv.org/abs/2611.18718">arXiv preprint</a></p>
