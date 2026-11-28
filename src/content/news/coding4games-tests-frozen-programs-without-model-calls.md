---
category: "coding"
summaryEn: "A benchmark covering 15 games gives coding agents room to iterate, then tests their frozen programs without model calls. The same setup can help assess whether a repetitive task is ready to run on its own."
summaryZh: "一项覆盖 15 款游戏的基准让编码 Agent 先迭代程序，再冻结版本、关闭模型调用做测试。这种验收方式也适用于准备独立运行的重复任务。"
tags: ["coding-agents", "game-automation", "benchmarks"]
titleEn: "Coding4Games tests game-playing programs with the model switched off"
titleZh: "Coding4Games 冻结游戏程序后，关掉模型再验收"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-11-29T06:02:29+08:00"
sources: [{"title": "Coding4Games: Can Modern Coding Agents Play Modern Video Games?", "url": "https://arxiv.org/abs/2611.31974"}]
---
<p lang="zh-CN">Coding4Games 在游戏程序提交测试前冻结选定版本，随后让程序在不调用语言模型推理的情况下独立运行。11 月 25 日公布的预印本摘要介绍了覆盖 15 款游戏的基准。开发阶段，编码 Agent 可以在沙盒中观察游戏画面，通过常规游戏输入与游戏交互，并据此迭代程序。测试阶段考察冻结版本的游戏表现和运行可靠性。</p>

<p lang="en">Coding4Games freezes the selected game-playing program before testing, then runs it independently with no language-model inference. The preprint abstract, announced November 25, describes a benchmark covering 15 games. During development, a coding agent can observe the game screen and interact through standard game inputs in a sandbox, using that feedback to revise the program. Testing measures the frozen build’s performance and reliability.</p>

<p lang="zh-CN">如果你想把反复调用模型的操作交给独立程序，可以借用这套验收设计。让 Agent 在开发阶段编写并调试控制逻辑，选定一个版本后，在独立回合中关闭模型调用，记录任务完成情况和多次运行的稳定性。这样测到的是你实际准备部署的版本能独立完成多少工作。<a href="https://arxiv.org/abs/2611.31974">Coding4Games 预印本</a></p>

<p lang="en">You can borrow this test design when moving a repetitive operation to a standalone program. Have the agent write and debug the control logic during development, freeze a build, then run independent trials with model calls disabled. Record which tasks the program completes and how consistently it completes them. That tells you how much work the build you plan to deploy can handle on its own. <a href="https://arxiv.org/abs/2611.31974">Coding4Games preprint</a></p>
