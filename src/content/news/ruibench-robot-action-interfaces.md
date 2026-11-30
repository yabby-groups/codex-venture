---
category: "agents"
summaryEn: "RUIBench held perception and control constant across robot interfaces. In simulation, a frontier agent scored between 45% and 81% depending on the interface, and agents sometimes declared success despite visible failures."
summaryZh: "RUIBench 在相同的感知和控制条件下比较机器人接口。模拟中，前沿 Agent 的成功率随接口在 45% 到 81% 之间变化，Agent 有时还会在失败可见时宣告成功。"
tags: ["robotics", "benchmarks", "action-interfaces"]
titleEn: "Changing only the robot interface moved simulated success from 45% to 81%"
titleZh: "只换机器人动作接口，模拟任务成功率从 45% 变到 81%"
editorial: {"score": 80, "tier": "standard", "audience": "adjacent"}
published: "2026-11-30T14:15:49+08:00"
sources: [{"title": "RUIBench: What Makes a Good Robot-Use Interface?", "url": "https://arxiv.org/abs/2611.31115"}]
---
<p lang="zh-CN">在 RUIBench 的模拟操作任务中，感知和控制条件相同，仅更换机器人动作接口，一个前沿 Agent 的任务成功率就在 45% 到 81% 之间变化。一个经过微调的 40 亿参数模型也有明显波动，成功率介于 13% 和 47% 之间。这些结果来自 Yanzhe Chen 等人 11 月 23 日提交的 arXiv 预印本。基准包含 30 项操作任务，配套框架提供 13 种接口。</p>

<p lang="en">In RUIBench’s simulated manipulation tasks, a frontier agent’s success rate ranged from 45% to 81% when the researchers changed only the robot action interface and kept perception and control fixed. A fine-tuned 4-billion-parameter model ranged from 13% to 47%. Yanzhe Chen and colleagues reported the results in an arXiv preprint submitted November 23. The benchmark covers 30 manipulation tasks, and its companion framework provides 13 interfaces.</p>

<p lang="zh-CN">作者发现，表现较好的接口能让模型少做一些决策，同时保留完成任务所需的反馈。他们还观察到，失败已经可见时，Agent 仍可能宣告成功。评审动作接口时，可以把「动作已执行」和「目标已达成」各写成一项可检查的条件。例如，放置动作执行后，另行检查物体是否留在目标区域。</p>

<p lang="en">The authors found that stronger interfaces spared the model some decisions while preserving feedback needed to complete the task. They also observed agents declaring success even when failure was visible. In an interface review, give action execution and goal completion their own checks. After a placement action, for example, check whether the object actually stayed in the target area.</p>
