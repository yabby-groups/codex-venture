---
category: "models"
summaryEn: "RVLM-X lets a vision-language model choose crops from the original image. On the authors’ generated map questions, it scored 71.4% against 55.5% for the strongest baseline."
summaryZh: "RVLM-X 让视觉语言模型自行选择要查看的原图局部。在作者生成的地图题上，它答对了 71.4%，最强基线为 55.5%。"
tags: ["vision-language-models", "image-cropping", "benchmarks"]
titleEn: "RVLM-X lets a vision model decide where to zoom in"
titleZh: "RVLM-X 让视觉模型自己决定放大哪里"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-29T02:31:18+08:00"
sources: [{"title": "RVLM-X: Towards a Universal VLM Harness", "url": "https://arxiv.org/abs/2611.31755"}]
---
<p lang="zh-CN">地图缩小后，小标签可能已经看不清，但回答问题往往还得把几个相距很远的位置联系起来。RVLM-X 预印本提出让视觉语言模型控制自己的读图范围。运行环境持有全分辨率原图，模型可以用代码选取局部，再递归调用自身查看需要的区域。</p>

<p lang="en">Shrinking a map can make small labels unreadable, even when answering a question requires connecting several distant locations. The RVLM-X preprint gives a vision-language model control over which parts of an image it sees. The full-resolution image stays in the execution environment, and the model uses code to select regions and recursively calls itself to inspect them.</p>

<p lang="zh-CN">在使用同一基础模型的比较中，作者报告 RVLM-X 在七项公开基准上均优于单次调用。在作者用程序生成的 MapGenBench 地图上，题目既要求辨认细节，也要求多步推理。RVLM-X 在留出的测试题上答对了 71.4%，最强基线为 55.5%。</p>

<p lang="en">With the same base model across methods, the authors report that RVLM-X outperformed a single call on all seven public benchmarks. They also built MapGenBench, a set of procedurally generated maps with questions that combine fine-detail reading and multi-step reasoning. RVLM-X answered 71.4% of held-out questions correctly, compared with 55.5% for the strongest baseline.</p>

<p lang="zh-CN">处理地图或密集图表时，可以用一类题目判断是否值得试按需裁切。答案既依赖缩放后容易消失的小字，又需要知道该细节在整张图中的位置。保留原图能让模型在选取局部时继续以整张图为参照。</p>

<p lang="en">For a map or dense chart, on-demand cropping is worth testing when the answer depends on both text that disappears after resizing and where that text sits in the image. Keeping the original lets the model use the full image as a reference when selecting a region.</p>
