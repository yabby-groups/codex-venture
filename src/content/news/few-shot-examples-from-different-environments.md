---
category: "agents"
summaryEn: "Examples drawn from several environments improved graph tracking across nine models. The study suggests a prompt test for agents that need to adapt when their environment changes."
summaryZh: "来自多个环境的示例改善了 9 个模型的图追踪表现。这个结果给需要适应环境变化的 Agent 提供了一种提示词对照思路。"
tags: ["few-shot-learning", "prompt-design", "agents"]
titleEn: "Few-shot examples from different environments improve graph tracking"
titleZh: "换几个环境来选示例，能改善模型的图追踪表现"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-29T13:46:03+08:00"
sources: [{"title": "Few-Shot Demonstrations Elicit the Use of In-Context World Representations in LLMs", "url": "https://arxiv.org/abs/2609.24352"}]
---
<p lang="zh-CN">Kohsei Matsutani 等人在预印本 v2 中报告，给模型看来自不同环境的少样本示例，可以改善图追踪任务中的预测。任务要求模型根据当前观测推断生成数据的图结构，再用它预测后续观测。作者在来自 7 个模型家族的 9 个模型上观察到改善，示例所用环境的图拓扑可以相同，也可以不同。</p>

<p lang="en">In version 2 of their preprint, Kohsei Matsutani and colleagues report that few-shot examples drawn from different environments improve prediction on a graph-tracking task. The task asks a model to infer the graph behind its current observations and use it to predict what comes next. The authors observed gains across nine models from seven families, using examples from environments whose graph topologies could be shared or different.</p>

<p lang="zh-CN">在图追踪实验中，作者干预了承载图信息的模型内部子空间，发现这比干预其他子空间更影响预测。对编写 Agent 提示词的开发者，一个直接的对照是固定示例数量和格式，一组只换同一环境里的输入，另一组从多个环境选例，再到两组都没见过的环境测任务完成率。论文提供的是选例假设，收益要在自己的任务上衡量。</p>

<p lang="en">In the graph-tracking experiments, intervening on the internal subspace that carried graph information hurt prediction more than intervening on other subspaces. Developers writing agent prompts can hold the number and format of examples fixed, vary inputs within one environment in one prompt, and draw examples from several environments in the other. Measuring task completion in environments held out from both prompts tests whether the idea transfers to their own workflow.</p>
