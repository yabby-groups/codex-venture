---
category: "models"
summaryEn: "GaokaoMathGen specifies the solution structure before generating problems. Teachers checked difficulty on the 60 candidates that demanded the most effort from a fixed solver."
summaryZh: "GaokaoMathGen 先指定解题结构再生成题目。教师复核覆盖了固定求解器开销最高的 60 道候选题。"
tags: ["gaokao", "math-generation", "evaluation"]
titleEn: "GaokaoMathGen gives AI-written exam problems a pivotal solution step"
titleZh: "让 AI 出高考数学压轴题，先指定解题的关键一步"
editorial: {"score": 72, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T12:35:04+08:00"
sources: [{"title": "GaokaoMathGen: Chinese Gaokao Mathematics Finale Problem Generation Controlled by Latent Reasoning Structures", "url": "https://arxiv.org/abs/2611.31823"}]
---
<p lang="zh-CN">让模型出一道高考数学压轴题，可以把要求细化到解题时必须用到的核心恒等式和关键一步。Qian Chen、Kun Zhu、Zhongyi Wang 和 Ling Chen 提出的 GaokaoMathGen 从种子题中提取解题结构，把知识点、方法、核心恒等式和关键步骤作为四项生成约束。预印本第二版于 11 月 25 日修订。</p>

<p lang="en">When asking a model to write a difficult Gaokao math problem, you can specify the central identity and the pivotal step the solution should require. GaokaoMathGen, proposed by Qian Chen, Kun Zhu, Zhongyi Wang, and Ling Chen, extracts solution structures from seed problems and uses four controls for generation: skills, method, core identity, and pivotal step. The second version of the preprint was revised on November 25.</p>

<p lang="zh-CN">作者报告，在 609 道已评分的候选题中，78.0% 通过逻辑质量筛选。教师复核集中在固定求解器开销最高的 60 道题，其中每道都被评为压轴或次压轴难度，有 1 道存在严重逻辑问题。这个结果适用于按求解开销挑出的子集。教研组可以借用这四项约束写出题要求，再分开检查题目逻辑和实际难度。<a href="https://arxiv.org/abs/2611.31823">arXiv 预印本</a></p>

<p lang="en">The authors report that 78.0% of 609 scored candidates passed their logical-quality filter. Teachers reviewed the 60 problems that took the most effort for a fixed solver. They judged all 60 to be at the difficulty of a final or penultimate exam problem, and found a serious logical issue in one. That finding applies to the subset selected by solver effort. Teachers can borrow the four controls when specifying a problem, then check logical soundness and actual difficulty separately. <a href="https://arxiv.org/abs/2611.31823">arXiv preprint</a></p>
