---
category: "models"
summaryEn: "Claude Opus 5.5 recovered most of the accuracy lost in a 4-bit quantization experiment on one small network. Given only the original weights, the tested models described the repair but left it out of their outputs."
summaryZh: "在一个小网络的 4 位量化实验里，Claude Opus 5.5 找回了大部分掉分。只给原始权重时，受测模型说得出修法，交回的权重却没用上。"
tags: ["claude", "quantization", "evaluation"]
titleEn: "Claude brought a small 4-bit network from 60.4% to 77.95% accuracy"
titleZh: "Claude 读完两套权重，把一个 4 位网络的准确率从 60.4% 拉回 77.95%"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T04:15:42+08:00"
sources: [{"title": "Can a Frontier LLM Repair a Quantized Network by Tool-Free Weight-Space Programming?", "url": "https://arxiv.org/abs/2611.33031"}]
---
<p lang="zh-CN">一个约 2 万参数的 CIFAR-10 卷积网络，用就近舍入压到 4 位后，测试准确率从 81.4% 掉到 60.4%。一项预印本报告，研究者把浮点权重和量化后的权重都以文本交给 Claude Opus 5.5，并告诉它准确率明显下滑。模型逐层给出一份修正，在 3×3 卷积核内平衡舍入误差，把这个 4 位网络的准确率拉回到 77.95%。模型作答时没有工具、数据或推理运行环境。<a href="https://arxiv.org/abs/2611.33031">arXiv 预印本</a></p>

<p lang="en">A roughly 20,000-parameter CIFAR-10 convolutional network went from 81.4% to 60.4% test accuracy after round-to-nearest 4-bit quantization. In a preprint, researchers report giving Claude Opus 5.5 both sets of weights as text and telling it that accuracy had dropped sharply. With one answer per layer, it balanced rounding errors within each 3×3 kernel and brought the 4-bit network back to 77.95%. The model had no tools, data, or way to run inference while answering. <a href="https://arxiv.org/abs/2611.33031">arXiv preprint</a></p>

<p lang="zh-CN">只给浮点权重、让模型从头量化时，受测模型能说出抵消舍入误差的办法，实际交回的权重却基本沿用了就近舍入。这个实验只覆盖一个小网络。拿类似任务测试模型时，可以把「给出原版、退化版和失败信号」与「只给原版」分成两组，分别检查模型交回的结果。</p>

<p lang="en">When given only the floating-point weights and asked to quantize them from scratch, the tested models could describe ways to cancel rounding errors, but the weights they returned mostly followed round-to-nearest. The experiment covered one small network. For a similar test, compare the outputs from two setups: one with the original, the degraded version, and a failure signal, and one with the original alone.</p>
