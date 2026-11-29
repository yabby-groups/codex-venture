---
category: "models"
summaryEn: "The VeriWorld preprint compares three ways of presenting the same 3D task. The comparison helps diagnose failures that disappear when a model gets explicit information about objects or locations."
summaryZh: "VeriWorld 预印本用三种输入呈现同一道 3D 任务，帮助开发者排查哪些错误会在补上显式的对象或位置信息后消失。"
tags: ["vision-language-models", "spatial-reasoning", "evaluation"]
titleEn: "VeriWorld tests what changes when a visual agent gets explicit object information"
titleZh: "视觉 Agent 选错对象时，VeriWorld 用同一道题对照三种输入"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-11-29T20:46:06+08:00"
sources: [{"title": "VeriWorld: A Verifiable Visual SWE-Bench for Spatial Reasoning in 3D Environments", "url": "https://arxiv.org/abs/2611.30226"}]
---
<p lang="zh-CN">视觉 Agent 选错对象时，可以把对象身份、当前状态或目标位置直接告诉它，再跑同一道题。Yan Zheng 等人在 11 月 23 日提交的 arXiv 预印本中介绍了 VeriWorld。这个基准让模型在交互式 3D 环境里执行动作，再用确定性的验证器检查结果。作者发现，显式提供任务所需的信息后，模型往往比自行从渲染画面中提取这些信息时表现更好。<a href="https://arxiv.org/abs/2611.30226">arXiv 预印本</a></p>

<p lang="en">When a visual agent picks the wrong object, rerun the same task with the object’s identity, current state, or target location supplied explicitly. In an arXiv preprint submitted on November 23, Yan Zheng and colleagues introduced VeriWorld, a benchmark that lets models execute actions in interactive 3D environments and checks the results with a deterministic verifier. The authors found that models often performed better when given task-relevant information explicitly than when they had to extract it from the rendered scene. <a href="https://arxiv.org/abs/2611.30226">arXiv preprint</a></p>

<p lang="zh-CN">在能明确区分输入通道的任务中，作者用同一实例、环境和验证器比较纯视觉、纯结构化以及两者结合的输入。其余任务族单独报告。如果你的测试环境也能做这组对照，可以固定动作接口，再看补上结构化信息能挽回哪些失败。这一步值得单独做，因为作者还发现，即使任务和输入条件相同，改变可用动作或评测的交互方式也会改变结果。</p>

<p lang="en">For tasks with clearly separable input channels, the authors compared visual-only, structured-only, and combined inputs on the same instance, environment, and verifier. They reported the remaining task families separately. If your test environment supports the same comparison, keep the action interface fixed and check which failures disappear when you add structured information. That control matters because the authors also found that changing the available actions or how the evaluation lets the model interact can affect outcomes even when the task and input condition stay the same.</p>
