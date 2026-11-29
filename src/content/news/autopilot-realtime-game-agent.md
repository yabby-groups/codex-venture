---
category: "agents"
summaryEn: "AutoPILOT lets a program keep playing between model calls. On a real-time browser game benchmark, the authors report 68.6% success versus 38.3% for VISTA with the same model and budget."
summaryZh: "AutoPILOT 让程序在两次模型调用之间继续操作。在实时浏览器游戏基准中，同模型、同预算下，作者报告的成功率为 68.6%，VISTA 为 38.3%。"
tags: ["visual-agents", "gameplay", "benchmarks"]
titleEn: "AutoPILOT keeps playing between model calls"
titleZh: "AutoPILOT 让游戏 Agent 在两次模型调用之间继续操作"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-30T05:03:08+08:00"
sources: [{"title": "AutoPILOT: A Visual Agent Harness for Real-Time Gameplay", "url": "https://arxiv.org/abs/2611.28202"}]
---
<p lang="zh-CN">在不停表的浏览器游戏里，AutoPILOT 可以让模型把接下来一段操作交给程序。Mark Zhao 等人在 11 月 25 日修订的预印本中报告，在 AFK-Bench 的实时设定下，同用 GPT-6.1 Sol、预算相同，AutoPILOT 的成功率为 68.6%，VISTA 为 38.3%。这套基准包含 120 款浏览器游戏，可在实时或暂停时钟的设定下运行。<a href="https://arxiv.org/abs/2611.28202">论文</a></p>

<p lang="en">In a browser game that keeps running, AutoPILOT lets the model hand off a stretch of play to a program. In their November 25 preprint revision, Mark Zhao and colleagues report a 68.6% success rate for AutoPILOT versus 38.3% for VISTA in AFK-Bench’s real-time setting, using GPT-6.1 Sol under the same budget. The benchmark covers 120 browser games that can run in real time or with the clock paused. <a href="https://arxiv.org/abs/2611.28202">Paper</a></p>

<p lang="zh-CN">VISTA 每次模型调用最多执行一个动作。AutoPILOT 还可以执行固定宏，或运行一段根据屏幕反馈调整动作的控制程序，直到程序交回控制权。作者另报告，在论文的游戏实验中，AutoPILOT 达到 VISTA 最终成功率所需的 API 成本只有后者的五分之一。</p>

<p lang="en">VISTA can execute at most one action per model call. AutoPILOT can also run a fixed macro or a controller that adjusts its actions based on what’s on screen until it hands control back. The authors also report that, in their game experiments, AutoPILOT matched VISTA’s final success rate at one-fifth of its API cost.</p>

<p lang="zh-CN">做实时视觉 Agent 原型时，可以据此划分动作。单次决策直接执行，顺序固定的动作用宏，需要随画面变化而调整的连续操作交给控制程序。再把模型调用留给程序需要交回控制权的节点。</p>

<p lang="en">For a real-time visual agent prototype, these three modes offer a way to divide up the work. Execute one-off decisions directly, use macros for fixed sequences, and delegate continuous actions that depend on screen changes to a controller. Call the model again at the points where the controller needs to hand back control.</p>
