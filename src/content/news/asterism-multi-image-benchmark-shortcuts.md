---
category: "models"
summaryEn: "An audit of 19 public benchmarks found that nearly a quarter of their questions could be answered with one image or the question alone. The same input comparison can help you check your own screenshot tests."
summaryZh: "一项审计发现，19 个公开多图基准中，近四分之一的题只需一张图或题干就能回答。用同样的输入对照，也能检查自己的截图评测。"
tags: ["asterism", "multimodal", "evaluation"]
titleEn: "Does your two-image test really need both images?"
titleZh: "你的双图测试，真的需要两张图吗？"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-29T14:04:53+08:00"
sources: [{"title": "ASTERISM: Do Multimodal LLMs Actually Look at All the Images?", "url": "https://arxiv.org/abs/2611.32316"}]
---
<p lang="zh-CN">给模型两张截图，答对了也未必说明它比较过两张图。Chanseul Cho 等人在 11 月 25 日修订的 ASTERISM 预印本中审计了 19 个公开多图基准的约 3.3 万道题，发现 24.2% 仅凭一张图或题干就能作答。即使题目确实需要多张图，作者也发现，模型在全图条件下答错时，多数错答与它只看一张图时给出的答案相同。</p>

<p lang="en">A correct answer about two screenshots can leave open whether the model compared them. In the November 25 revision of the ASTERISM preprint, Chanseul Cho and colleagues audited about 33,000 questions from 19 public multi-image benchmarks and found that 24.2% could be answered from one image or the question alone. Even when a question genuinely required multiple images, most wrong answers given with all images matched an answer the model had given with just one.</p>

<p lang="zh-CN">作者筛出了 1.87 万道需要多张图的题，组成 ASTERISM。检查自己的评测时，可以保留同一题干，分别给全图、逐张单图和纯题干，再对照标准答案。如果单图组也能答对，先检查那张图是否已经给足信息。例如，把「第二张截图里开关是什么状态？」改成「这个开关从第一张到第二张是打开了、关闭了，还是没变？」后一题要求读出两个时点的状态。</p>

<p lang="en">The authors built ASTERISM from 18,700 questions that require multiple images. To check your own evaluation, keep the question fixed and run it with all images, each image in isolation, and no images. Compare the results with the expected answer. If the model gets it right with one image, check whether that image already gives the answer away. For example, you could replace “What state is the toggle in on the second screenshot?” with “Did the toggle turn on, turn off, or stay the same between screenshots?” The second question requires reading the state at both points.</p>
