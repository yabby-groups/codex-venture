---
category: "agents"
summaryEn: "GoldiBench varies how much guidance an agent gets on the same editing task. The reported scores show how much can go wrong when the agent has to choose the settings."
summaryZh: "GoldiBench 给同一道编辑题设置三档提示。作者报告的成绩显示，当参数留给 Agent 自己决定时，修图和建模任务的通过率明显下降。"
tags: ["goldibench", "agent-evaluation", "creative-tools"]
titleEn: "Editing agents can follow settings. Can they choose them?"
titleZh: "编辑 Agent 知道该用哪个工具，能把效果调到位吗？"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-29T03:31:24+08:00"
sources: [{"title": "GoldiBench: Right Tools, Wrong Amount -- Benchmarking Agents on Effect Judgement in Professional Editing", "url": "https://arxiv.org/abs/2611.31590"}]
---
<p lang="zh-CN">工具和参数都给齐时，GoldiBench 预印本作者报告，规模在 40 亿参数及以上的受测模型走程序路线，成绩为 99%–100%。只给工具名、让模型自行决定效果强度时，程序路线的最佳通过率是 19%，图形界面路线则是 33%。后两个数字是各自路线的最佳成绩。</p>

<p lang="en">With both tools and parameter values specified, tested models with at least 4 billion parameters scored 99%–100% on GoldiBench’s programmatic route, the preprint authors report. When given only the tools and left to judge effect strength, the best pass rates were 19% for the programmatic route and 33% for the graphical interface.</p>

<p lang="zh-CN">基准覆盖 darktable、RawTherapee、GIMP、Inkscape 和 Blender，共 500 道题。每题的目标图由一段对 Agent 隐藏的程序渲染，再将 Agent 的编辑结果与目标图比较。评估自己的编辑助手时，可以用同一张原图和目标图做三轮，依次给出工具和参数、只给工具、只给目标。逐轮对照成品，就能看出哪些操作可以直接交给助手，哪些效果还得人工看片确认。<a href="https://arxiv.org/abs/2611.31590">GoldiBench 预印本</a></p>

<p lang="en">The benchmark spans 500 tasks in darktable, RawTherapee, GIMP, Inkscape, and Blender. A program hidden from the agent renders each target, and the edited result is compared with that target. To try the same idea with your own editing assistant, use one source image and one target across three runs. Specify the tools and values in the first, just the tools in the second, and only the goal in the third. Comparing the outputs shows which operations you can hand off and which effects still need a human eye. <a href="https://arxiv.org/abs/2611.31590">GoldiBench preprint</a></p>
