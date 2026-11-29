---
category: "models"
summaryEn: "Widening the frequency span recovered 0.9 dB for RayRoPE in a small-head configuration. Multi-view model comparisons can control for the actual band when changing head size."
summaryZh: "拓宽频率范围后，RayRoPE 的小注意力头配置追回了 0.9 dB。多视图模型缩小注意力头时，可以固定实际频带后再比较。"
tags: ["rope", "multi-view-vision", "novel-view-synthesis"]
titleEn: "A wider frequency band closes most of RayRoPE’s small-head gap"
titleZh: "拓宽频带后，RayRoPE 的小注意力头追回了大部分差距"
editorial: {"score": 70, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T13:46:03+08:00"
sources: [{"title": "Mind the Band: The Hidden Frequency Variable in Geometric RoPE", "url": "https://arxiv.org/abs/2611.32171"}]
---
<p lang="zh-CN">Seonghyun Jin、Youngmin Kim 和 Jong Chul Ye 在预印本中报告，RayRoPE 在 RealEstate10K 新视角合成实验的 47M 模型中追平最强基线，到了 25M 模型中则落后 1.2 dB。固定模型宽度、只改变注意力头尺寸时，也出现了类似变化。在每头 48 通道的配置中，把四个频率分布到最高与最低频率相差 243 倍的范围内，相比默认的 3 倍范围，追回了 0.9 dB。</p>

<p lang="en">In a preprint, Seonghyun Jin, Youngmin Kim, and Jong Chul Ye report that RayRoPE matched the strongest baseline in a 47M-parameter model for novel view synthesis on RealEstate10K, then fell 1.2 dB behind in a 25M model. Varying head size alone at fixed model width produced a similar shift. With 48 channels per head, spreading four frequencies over a 243-fold range from lowest to highest, up from the default threefold range, recovered 0.9 dB.</p>

<p lang="zh-CN">几何 RoPE 用坐标决定特征旋转的幅度，频带决定这些旋转随坐标变化的快慢。某些默认设置会让频率跨度随头维度一起变，缩小注意力头时就同时改了两个变量。比较算力预算下的多视图模型时，可以记录输入分辨率、图像块尺寸和实际频率范围，再固定频率范围复测不同的头尺寸。</p>

<p lang="en">Geometric RoPE rotates features according to coordinates, and the frequency band controls how quickly those rotations change with position. Some defaults tie the frequency span to head dimension, so shrinking the head changes two variables at once. When comparing multi-view models under a compute budget, record the input resolution, patch size, and actual frequency range, then hold that range fixed when retesting different head sizes.</p>
