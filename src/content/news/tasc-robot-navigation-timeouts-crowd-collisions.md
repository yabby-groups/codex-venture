---
category: "models"
summaryEn: "TASC kept timeouts below 0.5% at every simulated crowd density, while pedestrian collision rates rose from 4.5% with five pedestrians to 17.4% with ten. Both metrics belong in a navigation acceptance review."
summaryZh: "TASC 在各受测仿真人群密度下的超时率都低于 0.5%，行人碰撞率却从 5 人场景的 4.5% 升到 10 人场景的 17.4%。导航验收需要按密度同时看这两个指标。"
tags: ["robotics", "navigation", "simulation"]
titleEn: "A service robot rarely timed out in simulation, but hit more pedestrians in denser crowds"
titleZh: "服务机器人在仿真中很少超时，人一多却更容易撞到行人"
editorial: {"score": 65, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T16:04:47+08:00"
sources: [{"title": "TASC: Time-to-Collision Anticipation and Selective Crowd Attention for Non-Holonomic Service Robots", "url": "https://arxiv.org/abs/2611.29637"}]
---
<p lang="zh-CN">TASC 论文作者在 NVIDIA Isaac Lab 中评估了一套差速驱动服务机器人的导航策略。30,000 个仿真评估回合里，各受测人群密度下的超时率都低于 0.5%。行人碰撞率则从 5 人场景的 4.5% 升到 10 人场景的 17.4%。在更拥挤的场景里，超时依然少见，碰撞却明显增多。</p>

<p lang="en">The TASC authors evaluated a navigation policy for a differential-drive service robot in NVIDIA Isaac Lab. Across 30,000 simulated evaluation episodes, its timeout rate stayed below 0.5% at every crowd density tested. Pedestrian collision rates rose from 4.5% in scenes with five pedestrians to 17.4% with ten. Timeouts remained rare in denser scenes as collisions became more frequent.</p>

<p lang="zh-CN">做走廊或大厅的导航验收时，可以按人群密度分别列出超时率和碰撞率。这样能看出哪些场景即使很少超时，也应优先安排实机验证。论文由仿真模型生成行人行为，报告的百分比对应这些仿真条件。<a href="https://arxiv.org/abs/2611.29637">TASC 预印本</a></p>

<p lang="en">For corridor or lobby acceptance testing, report timeouts and collisions separately at each crowd density. That makes it easier to identify scenes that warrant on-robot testing even when timeouts are rare. The study modeled pedestrian behavior in simulation, and the reported percentages apply to those simulated conditions. <a href="https://arxiv.org/abs/2611.29637">TASC preprint</a></p>
