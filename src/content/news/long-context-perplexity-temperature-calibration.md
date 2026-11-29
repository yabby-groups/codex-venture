---
category: "models"
summaryEn: "In one 30K test, temperature calibration erased an apparent 7% perplexity advantage for block-sparse pretraining. For long-context comparisons, report both temperatures and check that normalization gains updated during training."
summaryZh: "一组 30K 测试中，块稀疏预训练约 7% 的困惑度优势在温度校准后消失。比较长上下文方案时，可以同时报告两种温度下的指标，并核对归一化增益是否实际更新。"
tags: ["long-context", "perplexity", "temperature-calibration", "attention"]
titleEn: "A 7% long-context perplexity gain vanished after temperature calibration"
titleZh: "校准温度后，一组长上下文测试的 7% 困惑度优势消失了"
editorial: {"score": 71, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T19:45:36+08:00"
sources: [{"title": "Attention Temperature Confounds Zero-Shot Context Extension", "url": "https://arxiv.org/abs/2611.31113"}]
---
<p lang="zh-CN">一项长上下文预印本用三组按随机种子配对、在 8K 上下文长度训练的 3.65 亿参数模型做比较。在其中一组的 30K 测试中，默认温度为 1 时，块稀疏预训练模型的困惑度比稠密基线低约 7%。用单一温度参数对 30K 测试中的输出 logits 做校准后，这项优势消失了。</p>

<p lang="en">A long-context preprint compares three seed-matched pairs of 365-million-parameter models trained at an 8K context length. In one pair’s 30K test, the block-sparse pretrained model had about 7% lower perplexity than the dense baseline at the default temperature of 1. After calibrating the output logits in the 30K test with a single temperature parameter, that advantage disappeared.</p>

<p lang="zh-CN">作者还发现，在纯 BF16 且没有主权重的实验设置里，归一化增益的更新量小到舍入后没有变化。如果你要根据超出训练长度后的困惑度决定是否换注意力方案，可以按模型和测试长度同时报告默认温度与校准温度下的困惑度，并抽查训练检查点里的归一化增益有没有实际更新。这两项检查针对论文里的困惑度比较，长文问答等任务仍需要单独评估。</p>

<p lang="en">The authors also found that under pure BF16 training without master weights, updates to normalization gains were small enough to round away. If you’re using perplexity beyond the training length to choose an attention scheme, report both default- and calibrated-temperature perplexity for each model and test length, and inspect training checkpoints to see whether the normalization gains moved. These checks address the paper’s perplexity comparison. Tasks such as long-document question answering still need their own evaluation.</p>
