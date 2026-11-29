---
category: "models"
summaryEn: "In the JECT authors’ experiments, asking a chest CT encoder to predict sections of radiology reports improved classification and localization. Conditioning the predictor on the report added little benefit for the encoder."
summaryZh: "JECT 作者的实验显示，让胸部 CT 编码器预测放射科报告章节改善了分类和定位。把报告作为预测器的输入条件，给编码器带来的额外收益较小。"
tags: ["chest-ct", "medical-imaging", "pretraining"]
titleEn: "JECT uses radiology reports as targets to help chest CT encoders localize findings"
titleZh: "遮住小结节后，模型可能猜成正常组织。JECT 用报告训练胸部 CT 编码器"
editorial: {"score": 71, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T11:45:43+08:00"
sources: [{"title": "JECT: Addressing the Context Shortcut in Joint-Embedding Predictive Learning for Chest CT", "url": "https://arxiv.org/abs/2611.31849"}]
---
<p lang="zh-CN">胸部 CT 里的一颗小结节被遮住后，周围解剖结构可能只支持一个看似合理的预测：那里也是正常组织。JECT 的作者把这种现象称为「上下文捷径」。在根据可见区域预测被遮挡区域表征的训练中，预测目标可能因此无法持续激励编码器保留小病灶信息。</p>

<p lang="en">Mask a small nodule in a chest CT scan and the surrounding anatomy may favor a plausible prediction of normal tissue. The JECT authors call this the context shortcut. When training a model to predict representations of masked regions from visible ones, the objective can lose its incentive to retain information about small lesions.</p>

<p lang="zh-CN">JECT 让放射科报告发挥两个作用。它给预测器提供条件，也让编码器从可见影像预测报告中按解剖部位划分的章节。在一项使用 17.3 万份 CT 体数据从头训练的研究中，作者报告，加入报告文本预测目标改善了分类与定位，而把报告作为预测条件给编码器带来的额外收益较小。对比预训练方案时，可以把病灶定位单独列为指标，直接看编码器是否保留了局部信息。</p>

<p lang="en">JECT gives radiology reports two roles. They condition the predictor, and their anatomy-specific sections serve as targets for the encoder to predict from the visible scan. In a study trained from scratch on 173,000 CT volumes, the authors report that adding the text-prediction objective improved classification and localization, while conditioning the predictor yielded little additional benefit for the encoder. When comparing pretraining setups, track lesion localization separately to see whether the encoder retains local information.</p>
