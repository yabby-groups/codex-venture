---
category: "agents"
summaryEn: "SpatialCraft tests whether a stored lesson helps an agent use tools by randomly withholding it across repeated runs of the same task."
summaryZh: "SpatialCraft 在同一任务的多次运行中随机省略一条经验，检验它有没有改善智能体的工具编排。"
tags: ["agent-memory", "tool-use", "spatial-reasoning"]
titleEn: "SpatialCraft tests agent memory by withholding one lesson at a time"
titleZh: "SpatialCraft 在同一道题里随机藏掉一条经验，检验它有没有用"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-29T04:31:44+08:00"
sources: [{"title": "SpatialCraft: Evolving Procedural Intelligence from Experience and Skills for Spatial Reasoning Agents", "url": "https://arxiv.org/abs/2611.31475"}]
---
<p lang="zh-CN">SpatialCraft 的作者用同一道空间推理题反复运行智能体，随机省略其中一条经验，观察结果怎样变化。这个设计让两组面对相同的题目难度，便于估计这条经验对工具编排是否有帮助。模型参数保持冻结，变化发生在外部记忆里。经验记录在某种条件下可以采取的动作，技能则保存具有启动和结束条件的多步流程。一条经验可以只在相关技能运行时出现，持续有帮助的经验会被并入该技能。</p>

<p lang="en">The authors of SpatialCraft repeatedly run an agent on the same spatial reasoning task and randomly withhold one stored lesson to see how the outcome changes. Holding task difficulty constant helps estimate whether that lesson improves tool orchestration. The model weights stay frozen while external memory changes. A lesson records an action to take under certain conditions, while a skill defines a multi-step procedure with explicit start and stop conditions. A lesson can surface only while the relevant skill is active, and consistently helpful lessons can be folded into that skill.</p>

<p lang="zh-CN">预印本的评估涵盖五个空间推理基准和四种底层模型。要判断一次失败留下的教训是否值得写进团队的 Skill，可以固定任务和可用工具，多跑几次，随机决定每次是否提供这条教训，再对照任务完成情况。其他类型的工作流也可以借用这个对照设计，收益需要在各自任务里测量。</p>

<p lang="en">The preprint’s evaluation covers five spatial reasoning benchmarks and four underlying models. If you’re deciding whether a lesson from one failure belongs in a team skill, keep the task and available tools fixed. Run it several times, randomly decide whether to supply the lesson on each run, and compare task completion. Other workflows can borrow the evaluation design and measure the benefit on their own tasks.</p>
