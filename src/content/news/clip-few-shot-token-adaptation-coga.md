---
category: "models"
summaryEn: "The CoGA preprint reports that changing visual tokens helped where frozen CLIP struggled and hurt where it already classified labeled examples well. Accuracy and prediction margins on those examples informed the adaptation choice."
summaryZh: "CoGA 预印本发现，视觉 token 干预在冻结版 CLIP 表现较差时带来提升，在它原本分得较好时反而拉低准确率。作者用少量标注图上的正确率和分类分差选择适配方式。"
tags: ["clip", "few-shot-learning"]
titleEn: "Changing CLIP’s visual tokens can hurt with one labeled image per class"
titleZh: "每类只有一张标注图时，改动 CLIP 的视觉 token 可能拉低准确率"
editorial: {"score": 70, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T19:31:46+08:00"
sources: [{"title": "Intervene or Trust CLIP? Competence-Gated Adaptation for Source-Free Cross-Domain Few-Shot Learning", "url": "https://arxiv.org/abs/2611.28104"}]
---
<p lang="zh-CN">在五类、每类只有一张标注图的跨域分类任务中，改动 CLIP 的视觉 token 有时会拉低准确率。CoGA 预印本的作者报告，按冻结版 CLIP 在标注样本上的表现分组后，视觉 token 干预在它错分大多数样本的组里提高了 0.72 个百分点，在它原本分得较好的组里降低了 1.31 个百分点。</p>

<p lang="en">Changing CLIP’s visual tokens can lower accuracy on cross-domain classification tasks with five classes and one labeled image per class. The authors of the CoGA preprint grouped tasks by how well frozen CLIP classified the labeled examples. Token intervention raised accuracy by 0.72 percentage points where frozen CLIP misclassified most examples and lowered it by 1.31 points where it already performed well.</p>

<p lang="zh-CN">CoGA 在训练前读取这批标注图上的正确率和分类分差，决定是干预视觉 token，还是将适配模型的预测与冻结模型的预测融合。论文报告的评估覆盖 BSCD-FSL 的四个目标域。若要把 CLIP 迁到新图像域，可以先记录这两个指标，再把冻结版 CLIP 和适配版放到同一批留出的样本上比较。<a href="https://arxiv.org/abs/2611.28104">CoGA 预印本</a></p>

<p lang="en">Before training, CoGA uses accuracy and classification margins on those labeled images to decide whether to intervene on the visual tokens or blend the adapted model’s predictions with those of the frozen model. The reported evaluation covers four target domains in BSCD-FSL. If you’re moving CLIP to a new image domain, you can record those two signals first, then compare frozen and adapted CLIP on the same held-out examples. <a href="https://arxiv.org/abs/2611.28104">CoGA preprint</a></p>
