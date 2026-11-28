---
category: "agents"
summaryEn: "On LIBERO-Pro, the step budget left after the slowest successful rollout helped flag programs that could fail on fresh simulation seeds."
summaryZh: "在 LIBERO-Pro 实验中，最慢一次成功试跑剩余的步数有助于找出可能在新仿真种子上失败的程序。"
tags: ["robotics", "simulation", "evaluation"]
titleEn: "Robot simulations all passed. How many steps did the slowest run have left?"
titleZh: "机器人仿真全过，最慢那次还剩几步？"
editorial: {"score": 75, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T06:45:16+08:00"
sources: [{"title": "MARGIN: A Risk-Aware Agent for Robot Program Refinement", "url": "https://arxiv.org/abs/2611.32093"}]
---
<p lang="zh-CN">在 MARGIN 论文的 LIBERO-Pro 复现实验中，80 项任务里有 78 个程序通过了全部开发阶段试跑，但其中仍有程序在未见随机种子上失败。作者用最慢的一次成功试跑算出一个余量指标，即执行结束时剩余步数占总预算的比例。</p>

<p lang="en">In the MARGIN paper’s LIBERO-Pro reproduction, programs for 78 of 80 tasks passed every development rollout, yet some still failed on unseen random seeds. The authors measured headroom from the slowest successful rollout by taking the share of the step budget still available when that run finished.</p>

<p lang="zh-CN">在这组实验中，余量区分未见种子上成败的 AUC 为 0.774，低余量程序的失败风险是比较组的 2.97 倍。对需要分配仿真预算的团队，这个指标提供了一条排序依据。开发试跑全通过时，可以先给余量最小的程序追加新种子，看看成功能否维持。论文中的数值来自基准实验。</p>

<p lang="en">In that experiment, headroom distinguished successes from failures on unseen seeds with an AUC of 0.774, and low-headroom programs had 2.97 times the failure risk of the comparison group. That gives teams a way to prioritize simulation runs. When development rollouts all pass, spend the next runs on fresh seeds for the programs that finished with the least headroom. The reported figures come from benchmark experiments.</p>
