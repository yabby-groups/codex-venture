---
category: "image"
summaryEn: "Apple researchers describe a model that uses per-layer masks to generate transparent foregrounds and an inpainted background from a photo."
summaryZh: "Apple 研究人员介绍一种照片拆层方法：根据逐层蒙版生成透明前景，并补出被遮挡的背景。"
tags: ["apple", "image-editing", "research"]
titleEn: "PhotoPeel separates a photo into layers and fills in the hidden background"
titleZh: "PhotoPeel 把照片拆成透明图层，还会补出被遮挡的背景"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-17T22:00:49+08:00"
sources: [{"title": "PhotoPeel: Decomposing Photos into Multiple Layers", "url": "https://machinelearning.apple.com/research/photopeel-layer-decomposition"}]
---
<p lang="zh-CN">把照片拆成可编辑图层时，移走前景物体还会留下一个问题：原来被挡住的背景是什么？Apple 研究论文介绍的 PhotoPeel 接收一张图和每个图层对应的蒙版，同时生成多个带透明度的前景图层和一张补全后的背景。</p>

<p lang="en">Turning a photo into editable layers leaves a problem when a foreground object is moved: what belongs behind it? Apple’s PhotoPeel research describes a system that takes an image and a mask for each layer, then jointly generates multiple transparent foreground layers and an inpainted background.</p>

<p lang="zh-CN">论文作者将前景透明度表示为灰度图，让模型已有的 RGB 图像编码器分别处理颜色和透明度，并在适配扩散模型时保持该编码器冻结。作者还介绍了用于训练的合成数据集 PhotoPeel-170k。研究摘要报告了真实图像基准上的表现，但没有在所给资料中说明产品可用性；补出的遮挡区域是模型生成的内容，不能当作对原场景的记录。</p>

<p lang="en">The authors represent foreground transparency as a grayscale image, allowing the model’s existing RGB image encoder to handle color and alpha separately while remaining frozen as the diffusion model is adapted. They also introduce PhotoPeel-170k, a synthetic training dataset. The research abstract reports performance on real-image benchmarks, but the supplied material does not establish product availability. Inpainted regions are generated content, not a record of what was actually hidden.</p>
