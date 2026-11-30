---
category: "agents"
summaryEn: "Researchers report that a 27B agent traced its actionless replies to a pattern in its hidden states, edited one tensor, and completed more held-out household tasks at the same cost per step."
summaryZh: "研究者报告，一个 27B Agent 从运行记录追查为何回复写满也没发出动作，修改一块权重后，在每步成本相同的情况下完成了更多留出家务任务。"
tags: ["embodied-agents", "weight-editing", "evaluation"]
titleEn: "A household agent kept running out of tokens. It edited one of its own weight tensors"
titleZh: "家务 Agent 用光 token 还没行动，于是改了自己的一块权重"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-30T12:46:20+08:00"
sources: [{"title": "Self-Upgrading Embodied Agents", "url": "https://arxiv.org/abs/2611.31117"}]
---
<p lang="zh-CN">在家务任务环境里，一个 270 亿参数的 Agent 有时会把回复写到 token 上限，连一个动作都没发出。Jiajun Fan 等人的预印本描述了它如何在任务之间检查运行记录，把这个模式追溯到隐藏状态中的一个方向，再修改一块权重张量。Agent 在练习任务中将修改版与原版对照，只保留通过比较的改动。<a href="https://arxiv.org/abs/2611.31117">arXiv 预印本</a></p>

<p lang="en">In a household task environment, a 27B-parameter agent sometimes wrote until it hit the token limit without issuing a single action. A preprint by Jiajun Fan and colleagues describes how the agent reviewed its logs between tasks, traced the pattern to a direction in its hidden states, and edited one weight tensor. It tested the edit against its original weights on practice tasks and kept the change that passed that comparison. <a href="https://arxiv.org/abs/2611.31117">arXiv preprint</a></p>

<p lang="zh-CN">作者报告，在数千个留出回合中，保留下来的这次编辑让 Agent 完成了更多任务，每步成本相同。实验覆盖的是这次权重编辑和论文里的家务任务环境。调试自己的 Agent 时，可以先量一项更直接的指标：有多少步用完了生成预算，却没发出动作？</p>

<p lang="en">The authors report that the retained edit led to more completed tasks across thousands of held-out episodes at the same cost per step. The result covers this weight edit in the paper’s household task environment. For developers debugging their own agents, there’s a simpler metric to start with: how often does a step exhaust its generation budget without issuing an action?</p>
