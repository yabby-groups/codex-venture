---
category: "models"
summaryEn: "A two-dimensional Transformer learns to retrieve the most recent even digit. The authors’ plots let readers trace how attention moves a token representation across the output layer’s decision boundaries."
summaryZh: "一个二维 Transformer 学会找回最近出现的偶数。论文的图解让读者沿着一次前向传播，看清注意力怎样改变 token 表示，以及输出层如何据此选出答案。"
tags: ["transformers", "interpretability", "attention"]
titleEn: "How a two-dimensional Transformer finds the most recent even digit"
titleZh: "一个二维 Transformer 怎样找回最近出现的偶数"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-30T10:45:39+08:00"
sources: [{"title": "Fully Interpretable Minimal Transformers: From Geometry to Algorithm", "url": "https://arxiv.org/abs/2610.09838"}]
---
<p lang="zh-CN">遇到加号时，一个嵌入和注意力头都只有两维的 Transformer 要预测序列里最近出现的偶数。Raneem Mahajne 和 Toviah Moldwin 在 2026 年 11 月 23 日修订的论文中，把这个模型的内部表示画在二维平面上。读者可以从带有位置信息的 token 表示出发，一路跟到输出层的决策边界。</p>

<p lang="en">When a plus sign appears, a Transformer with two-dimensional embeddings and attention heads has to predict the most recent even digit in the sequence. In their paper revised on November 23, 2026, Raneem Mahajne and Toviah Moldwin plot the model’s internal representations in two dimensions. Readers can follow a token from its position-aware representation all the way to the output layer’s decision boundaries.</p>

<p lang="zh-CN">顺着图看一次前向传播，可以把注意力里的两个操作对应起来。查询向量 Q 与键向量 K 的点积决定注意力权重，这些权重再用于组合值向量 V。作者展示了注意力输出如何改变残差流里的表示，使它进入输出层预测正确偶数的区域。这套图解适用于论文中的二维模型和偶数回溯任务。<a href="https://arxiv.org/abs/2610.09838">论文原文</a></p>

<p lang="en">The plots connect two parts of the attention calculation in a single forward pass. Dot products between query and key vectors determine the attention weights, which are then used to combine the value vectors. The authors show how the attention output shifts the representation in the residual stream into the region where the output layer predicts the correct even digit. The walkthrough covers the paper’s two-dimensional model and its even-digit recall task. <a href="https://arxiv.org/abs/2610.09838">Read the paper</a></p>
