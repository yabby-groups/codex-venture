---
category: "agents"
summaryEn: "TrialAgentBench reruns agents’ analysis code on fresh simulated trials and separately scores decisions about further investment under time and budget limits."
summaryZh: "TrialAgentBench 在新的模拟试验上重跑 Agent 的分析代码，并单独给时间和预算约束下的后续投入决策打分。"
tags: ["clinical-trials", "agent-evaluation", "simulation"]
titleEn: "TrialAgentBench asks whether an agent should pay for another trial"
titleZh: "会分析一次试验之后，Agent 知道该不该花钱再做一次吗？"
editorial: {"score": 73, "tier": "standard", "audience": "vertical"}
published: "2026-11-30T13:05:29+08:00"
sources: [{"title": "TrialAgentBench: Evaluating AI Agents for Clinical-Trial Analysis and Long-Horizon Drug-Development Decisions", "url": "https://arxiv.org/abs/2611.30916"}]
---
<p lang="zh-CN">追加一次模拟试验要花时间和预算，这笔投入值不值，在 TrialAgentBench 里单独计分。Bradley Segal、William Bolton、Philip Torr、David Clifton 和 Lei Clifton 在 2026 年 11 月 23 日提交的预印本中介绍了近 3,500 项公开任务，并报告对 24 个模型的评测。任务使用虚构药企的记录和真值已知的模拟试验，既考单次分析，也考多阶段项目决策。</p>

<p lang="en">Running another simulated trial costs time and money. TrialAgentBench gives the decision to spend those resources its own score. In a preprint submitted on November 23, 2026, Bradley Segal, William Bolton, Philip Torr, David Clifton, and Lei Clifton describe nearly 3,500 public tasks and report evaluations of 24 models. The tasks use records from a fictional drug sponsor and simulated trials with known ground truth to assess both individual analyses and decisions across a program.</p>

<p lang="zh-CN">评测会在新的模拟试验上重跑分析代码，再按预算和时间约束下的决策结果为整个项目打分。作者报告，在所测任务里，面对不确定证据作出下一步决定，仍是表现最好的 Agent 的难点。为临床研发助手设计验收时，可以把代码换一批数据还能否成立，以及追加证据或停止投入带来的结果，设成两项评分。论文的结果来自模拟环境，适用范围是基准内的表现。</p>

<p lang="en">The benchmark reruns the analysis code on fresh simulated trials, then scores each program by the outcome of its decisions under time and budget constraints. The authors report that deciding what to do with uncertain evidence remained difficult for the strongest agents they tested. Teams evaluating a clinical research assistant can score two things separately: whether the analysis holds up on fresh data and what happens when the agent gathers more evidence or stops. The reported results describe performance in simulation.</p>
