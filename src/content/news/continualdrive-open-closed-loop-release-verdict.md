---
category: "models"
summaryEn: "ContinualDrive evaluates the same driving-planner checkpoints against a deployed baseline in open and closed loop. The two views can give opposite answers about whether an update improved PlanTF."
summaryZh: "ContinualDrive 用开环和闭环评估同一批规划器检查点，并与部署基线比较。对 PlanTF 的更新，两种评估可能给出相反的结论。"
tags: ["autonomous-driving", "continual-learning", "evaluation"]
titleEn: "PlanTF’s update looked better in open loop and worse in closed loop"
titleZh: "PlanTF 更新后开环误差有时更小，闭环评分却一致下降"
editorial: {"score": 73, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T07:45:29+08:00"
sources: [{"title": "ContinualDrive: A Deployment-Anchored, Multi-Axis Benchmark for Continual Updates of Learned Driving Planners", "url": "https://arxiv.org/abs/2611.32529"}]
---
<p lang="zh-CN">在 ContinualDrive 的核心实验中，PlanTF 更新后的最终检查点有一半实验按开环平均位移误差排在部署基线之前。用闭环给同一批检查点评分时，所有闭环指标都把最终检查点排在部署基线之后。作者用真实的 nuPlan 日志，按场景类型分批更新 PlanTF 和 Diffusion Planner，再对相同检查点做开环与闭环评估。</p>

<p lang="en">In half of ContinualDrive’s core PlanTF runs, the final checkpoint ranked ahead of the deployed baseline on open-loop average displacement error. Every closed-loop metric ranked it below the deployed baseline. The authors updated PlanTF and Diffusion Planner on real nuPlan logs grouped by scenario type, then evaluated the same checkpoints in both open and closed loop.</p>

<p lang="zh-CN">开环位移误差衡量预测轨迹与记录轨迹相差多远。闭环评估还会把规划器的动作带入后续状态，下一步要处理的情形也会随之改变。对增量更新的发布评审，这组结果提供了一个具体检查项：让同一批候选检查点在两种评估里都与当前部署版本比较，看看结论是否一致。论文中的排序反转来自 PlanTF 的核心实验。</p>

<p lang="en">Open-loop displacement error measures how far the predicted trajectory deviates from the logged trajectory. In closed loop, the planner’s actions also change the state it encounters on the next step. For an incremental update, the study suggests comparing the same candidate checkpoints with the deployed version in both evaluation modes and checking whether they agree. The reported reversal comes from the core PlanTF runs.</p>
