---
category: "image"
summaryEn: "A preprint uses labeled reference images to turn frozen vision features into detection boxes. Adding predicted depth reduced counting error for both encoders in the aerial pineapple experiment."
summaryZh: "论文用参考图像的标注把冻结视觉特征转成检测框。在航拍菠萝实验中，加入预测深度后，两种受测编码器的计数误差均下降。"
tags: ["object-detection", "few-shot-learning", "aerial-imagery"]
titleEn: "Counting pineapples from the air with a frozen vision encoder"
titleZh: "用冻结的视觉编码器在航拍图里数菠萝"
editorial: {"score": 74, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T16:15:53+08:00"
sources: [{"title": "Decoding Frozen Vision Representations for Training-Free Few-Shot Pineapple Detection", "url": "https://arxiv.org/abs/2611.28442"}]
---
<p lang="zh-CN">一组带框标注的参考图像，可以把冻结的视觉编码器变成航拍菠萝检测器。论文作者用参考图估计前景和背景的特征差异，再给新图像中的各个图块打分，用自适应阈值和从参考图得到的几何信息生成检测框。编码器保持冻结，检测也无需训练额外的检测头。<a href="https://arxiv.org/abs/2611.28442">论文记录</a></p>

<p lang="en">A set of reference images with bounding-box annotations can turn a frozen vision encoder into a detector for pineapples in aerial imagery. The authors estimate how foreground and background features differ in the reference images, score patches in a new image, and turn the scores into boxes using an adaptive threshold and geometry derived from the reference set. The encoder stays frozen and the method requires no trained detection head. <a href="https://arxiv.org/abs/2611.28442">Paper record</a></p>

<p lang="zh-CN">在航拍菠萝实验中，作者报告该方法在所有受测参考集规模下均超过 PET-DINO 和 GeCo2。对两种受测编码器，融合 RGB 和预测深度都降低了计数误差。论文还介绍了包含 4,908 张航拍图、其中 1,995 张有标注的数据集，划分时考虑了数据泄漏。做类似的少标注计数项目时，可以先在同一测试划分上比较纯 RGB 和 RGB 加预测深度的计数误差，再决定是否投入微调。</p>

<p lang="en">On the aerial pineapple task, the authors report that the method beat PET-DINO and GeCo2 at every tested reference-set size. Combining RGB with predicted depth reduced counting error for both tested encoders. The paper also describes a dataset of 4,908 aerial frames, including 1,995 annotated frames, with splits designed to reduce leakage. For a similar counting project with limited labels, you can compare counting error for RGB alone and RGB with predicted depth on the same test split before investing in fine-tuning.</p>
