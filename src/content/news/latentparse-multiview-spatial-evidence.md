---
category: "models"
summaryEn: "LatentParse turns encoder features into a text report the answering model reads alongside the photos. The authors report modest average gains across five tested models."
summaryZh: "LatentParse 把编码器特征整理成文字报告，和照片一起交给问答模型。作者在五个受测模型上观察到小幅平均提升。"
tags: ["latentparse", "vision-language-models", "spatial-reasoning"]
titleEn: "LatentParse matches objects across photos before the model answers"
titleZh: "LatentParse 先找出两张照片里的同一物体，再让模型回答"
editorial: {"score": 78, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T20:04:34+08:00"
sources: [{"title": "Parsing Visual Latents for Multimodal Spatial Reasoning", "url": "https://arxiv.org/abs/2611.31021"}]
---
<p lang="zh-CN">判断两张照片里是不是同一把椅子，LatentParse 会先用工具定位物体、找出它在另一张照片中的对应位置，再把观察写成简短报告。问答模型同时收到这份报告和原图。作者在 11 月 24 日的预印本记录中说，他们也试过把视觉编码器的特征直接渲染成灰度图放进上下文，这种做法没有带来提升。</p>

<p lang="en">To decide whether two photos show the same chair, LatentParse can first use tools to locate the object and find its match in the other view. It turns those observations into a short report and passes it to the answering model alongside the original photos. In the November 24 preprint record, the authors say they also tried feeding the model grayscale images of the encoder features directly. That approach brought no improvement.</p>

<p lang="zh-CN">这套方法无需额外训练。作者报告，在三个基准上，五个受测模型相对只看照片的基线平均提高了 0.7 至 2.4 个百分点。其中，Qwen3.8-27B 在 MMSI-Bench 上从 34.4% 升到 39.5%。对多视角巡检或问答应用，这份报告提供了一个可检查的中间结果。可以先用物体对应和相机运动两类题，分别核对报告里的观察是否正确，以及这些观察有没有改善最终回答。</p>

<p lang="en">The method requires no additional training. Across three benchmarks, the authors report average gains of 0.7 to 2.4 percentage points for the five tested models over a photos-only baseline. Qwen3.8-27B rose from 34.4% to 39.5% on MMSI-Bench. In a multi-view inspection or question-answering app, the report gives developers an intermediate result they can inspect. Object matching and camera motion questions offer a starting point for checking both the observations in the report and their effect on the final answer.</p>
