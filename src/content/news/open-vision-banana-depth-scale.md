---
category: "image"
summaryEn: "The preprint reports a wide gap between depth scores with and without scale alignment, a distinction that matters when a vision pipeline needs real-world distances."
summaryZh: "Open Vision Banana 的深度分数在尺度对齐前后差距很大。把生成的深度图接进测距环节前，要看未对齐的成绩。"
tags: ["depth-estimation", "image-generation", "computer-vision"]
titleEn: "Open Vision Banana’s depth scores drop without scale alignment"
titleZh: "去掉尺度对齐，Open Vision Banana 的深度分数明显下降"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-11-30T15:33:46+08:00"
sources: [{"title": "Open Vision Banana: An Open Framework for Unified Visual Perception through Generation in RGB Space", "url": "https://arxiv.org/abs/2611.28489"}]
---
<p lang="zh-CN">Open Vision Banana 在 NYUv2 深度评测中的 δ₁，经过中位数尺度对齐后，训练期间一直在 0.89–0.93 之间。去掉这一步，分数在 0.11–0.50 之间波动。Xu Lin 等人在 2026 年 11 月 21 日提交的预印本中报告了这组差距。对齐会用参考深度校正整体尺度，因此两组分数对应不同的使用条件。</p>

<p lang="en">Open Vision Banana’s NYUv2 depth score, δ₁, stayed between 0.89 and 0.93 during training after median scale alignment. Without that adjustment, it fluctuated between 0.11 and 0.50. Xu Lin and colleagues reported the gap in a preprint submitted on November 21, 2026. Alignment uses reference depth to correct the overall scale, so the two scores reflect different conditions of use.</p>

<p lang="zh-CN">作者用同一个低秩适配器，让 7B 的 Qwen-Image-2.1 同时生成深度和分割结果。他们还报告，集成十个随机种子的输出后，未对齐的 δ₁ 从 0.348 提高到 0.516，无需重新训练。若深度图只用于构图或判断遮挡，可以先检查相对几何。若下游要估算距离或尺寸，选型时还要看未对齐的指标，以及单次生成的尺度能否满足需求。</p>

<p lang="en">The authors used one low-rank adapter to make the 7B Qwen-Image-2.1 generator produce both depth and segmentation outputs. They also report that combining outputs from ten random seeds lifted unaligned δ₁ from 0.348 to 0.516 without retraining. For composition or occlusion, start by checking relative geometry. If the pipeline needs distances or dimensions, examine unaligned scores and check whether the scale from a single generation meets your requirements.</p>
