---
category: "video"
summaryEn: "MSI compresses redundant features from nearby frames without retraining. The authors report a memory bank reduction of up to 25% while maintaining segmentation accuracy on their benchmarks."
summaryZh: "MSI 无需重训就能压缩相邻帧的冗余特征。作者报告，测试中的分割准确率得以维持，记忆库占用最多减少四分之一。"
tags: ["video-object-segmentation", "memory", "computer-vision"]
titleEn: "MSI cut the video segmentation memory bank by up to 25%"
titleZh: "相邻帧特征有重叠，MSI 让视频分割记忆库最多缩小 25%"
editorial: {"score": 73, "tier": "standard", "audience": "vertical"}
published: "2026-11-30T12:46:20+08:00"
sources: [{"title": "Efficient Memory-Constrained Video Object Segmentation via Subspace Optimization", "url": "https://arxiv.org/abs/2611.28087"}]
---
<p lang="zh-CN">视频对象分割模型会把历史帧的特征存进记忆库，而相邻帧存下的特征常高度重叠。Hai-Anh Le、Le-Trung Nguyen 和 Enzo Tartaglione 提出的 Memory Subspace Iteration（MSI）利用相邻帧低秩子空间的重叠来压缩特征，无需重训。作者在标准视频对象分割基准上报告，多种架构维持了分割准确率，记忆库占用最多降低 25%。<a href="https://arxiv.org/abs/2611.28087">arXiv 预印本</a></p>

<p lang="en">Video object segmentation models store features from past frames in a memory bank, and nearby frames often contribute overlapping features. Memory Subspace Iteration (MSI), proposed by Hai-Anh Le, Le-Trung Nguyen, and Enzo Tartaglione, compresses those features by exploiting overlap in their low-rank subspaces, without retraining. The authors report that multiple architectures maintained segmentation accuracy on standard benchmarks while cutting the memory bank footprint by up to 25%. <a href="https://arxiv.org/abs/2611.28087">arXiv preprint</a></p>

<p lang="zh-CN">如果长视频跑不动，先看历史帧的记忆库是不是瓶颈。测试 MSI 时，可以分别记录记忆库占用和整次推理的峰值显存，再挑一段对象被遮挡后重新出现的视频检查蒙版。论文报告的 25% 对应记忆库这一项。</p>

<p lang="en">If a long clip hits a memory limit, first check whether the bank of past-frame features is the bottleneck. When evaluating MSI, measure the bank footprint and peak GPU memory separately, then check the mask on a clip where the object disappears behind something and returns. The paper’s 25% figure applies to the memory bank.</p>
