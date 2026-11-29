---
category: "models"
summaryEn: "ExSD shuffles evidence during training to reduce sensitivity to its position. In the preprint, its clearest gain over CORD appears at the worst positions in longer document lists."
summaryZh: "ExSD 训练时打乱证据文档的位置，减轻模型对文档位置的依赖。预印本报告，与 CORD 相比，明确的提升出现在较长文档列表的最差位置上。"
tags: ["exsd", "rag", "position-bias"]
titleEn: "ExSD targets the positions where multi-document RAG answers worst"
titleZh: "答案文档一挪位置就答错，ExSD 用小适配器改善最差位置"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-11-30T07:16:23+08:00"
sources: [{"title": "Make Position Uninformative: Exchangeable Self-Distillation Flattens the Lost-in-the-Middle Curve", "url": "https://arxiv.org/abs/2611.28638"}]
---
<p lang="zh-CN">ExSD 训练一个小适配器，让模型在答案文档被放到不同位置时，仍能复现它单独阅读该文档时的回答。训练时，研究者打乱包含答案文档和干扰文档的上下文，用模型自己的回答作为训练目标。作者报告，在六个参数量从 15 亿到 320 亿的模型上，相比冻结模型，ExSD 提升了平均准确率和表现最差位置的准确率。<a href="https://arxiv.org/abs/2611.28638">arXiv v1 预印本</a></p>

<p lang="en">ExSD trains a small adapter to reproduce the answer a model gives when it reads the relevant document on its own, even when that document moves around in a larger context. The researchers shuffle contexts containing the answer document and distractors, then use the model’s own answers as training targets. Across six models ranging from 1.5 billion to 32 billion parameters, the authors report higher average and worst-position accuracy than with the frozen models. <a href="https://arxiv.org/abs/2611.28638">arXiv v1 preprint</a></p>

<p lang="zh-CN">与 CORD 相比，作者报告的平均准确率差异未达到统计显著水平。在包含 20 份和 30 份文档的设置中，ExSD 的最差位置准确率有显著提升。测试自己的 RAG 时，可以固定问题、答案文档和干扰文档的相对顺序，只移动答案文档，然后在同一批问题上按位置统计准确率。把平均值和最低值一起记录，就能看出是否值得为位置偏差单独做微调。<a href="https://arxiv.org/abs/2611.28638">实验对照见预印本摘要</a></p>

<p lang="en">Against CORD, the authors report no statistically significant difference in average accuracy. ExSD significantly improved worst-position accuracy in the 20- and 30-document settings. To test your own RAG system, keep the questions and documents fixed, preserve the relative order of the distractors, and move only the answer document. Score the same questions at each position and record both the average and the lowest score to judge whether position bias warrants dedicated fine-tuning. <a href="https://arxiv.org/abs/2611.28638">Comparison in the preprint abstract</a></p>
