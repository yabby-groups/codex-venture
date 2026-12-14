---
category: "agents"
summaryEn: "A research interface preserves alternative execution paths when users correct a spreadsheet agent. A 16-person evaluation offers an early look at how that changes intervention."
summaryZh: "研究界面 Pista 允许用户从表格 Agent 的某一步分叉并比较结果。一项 16 人评估初步观察了这种设计如何改变中途纠错。"
tags: ["spreadsheet-agents", "human-ai-interaction", "research"]
titleEn: "Pista lets users branch a spreadsheet agent’s work at any step"
titleZh: "表格 Agent 改错一步，Pista 让用户从那里分叉"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-14T18:00:49+08:00"
sources: [{"title": "Pista: Path-Preserving Steering of Spreadsheet Agents", "url": "https://arxiv.org/abs/2604.20070"}]
---
<p lang="zh-CN">表格 Agent 改错了某一步，用户能否从那里另开一条执行路径，同时保留原来的结果？Pista 论文提出了这样的界面：用户修改某一步时，系统保留两条路径，供人切换和比较；每一步还配有现场解释，并展示改动涉及的公式、来源范围和输出范围。</p>

<p lang="en">When a spreadsheet agent makes a mistake, could a user branch from that step while keeping the original result? The Pista paper presents an interface designed for that choice: an edit forks execution, preserving both paths for comparison. Each step also has an in-place explanation and shows the formula, source range, and output range behind a change.</p>

<p lang="zh-CN">作者报告，在一项 16 人的组内对照评估中，10 人使用了执行分叉，15 人使用了路径导航。与基线 Agent 相比，参与者对改动的解释深度得分更高（4.38 对 2.94），平均整任务重提示次数更少（2.19 对 4.00），两组任务成功率相近。研究规模较小，这些结果说明了该界面在研究条件下的表现，不能直接推及所有表格工作。</p>

<p lang="en">In a 16-person within-subjects evaluation, the authors report that 10 participants branched execution and 15 navigated between paths. Compared with a baseline agent, participants scored higher on the depth of their explanations of changes (4.38 versus 2.94) and used fewer whole-task re-prompts on average (2.19 versus 4.00), with comparable task success. The study is small, so its findings describe performance under the study conditions rather than all spreadsheet work.</p>
