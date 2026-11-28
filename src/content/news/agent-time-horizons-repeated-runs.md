---
category: "agents"
summaryEn: "A preprint shows how the same cross-task success curve can arise from different patterns of failure within a task. Repeating the same task provides more evidence under explicit assumptions."
summaryZh: "一篇预印本指出，不同的任务内失败风险走势可以产生相同的跨任务成功率曲线。在明确的假设下，重复运行同一道题可以提供更多证据。"
tags: ["agent-evaluation", "time-horizons", "benchmarks"]
titleEn: "Agent time-horizon curves can’t tell you when to stop a run"
titleZh: "Agent 任务时长曲线看不出何时该中断一次运行"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T05:01:54+08:00"
sources: [{"title": "Within-task hazards of AI agents: unidentified by time-horizon curves, identified by repeated runs", "url": "https://arxiv.org/abs/2611.32415"}]
---
<p lang="zh-CN">Agent 任务时长曲线的横轴，通常是人类完成整道任务需要多久。想判断已经跑了十分钟的 Agent 是否值得继续等，需要的是同一道任务内的失败风险。预印本给出一个数学反例：即使每类任务各自的失败风险始终恒定，把它们汇总起来，也能得到曾被解读为任务内风险递减的曲线。</p>

<p lang="en">An agent time-horizon curve typically uses the time a human needs to finish the whole task as its horizontal axis. Deciding whether to keep waiting for an agent that has already run for ten minutes requires evidence about failure risk within a task. The preprint gives a mathematical counterexample. Pooling task groups that each have a constant failure hazard can produce the same curve that earlier analyses read as evidence of a declining within-task hazard.</p>

<p lang="zh-CN">同一道题跑两次，可以多得到一个观测量，即两次都成功的概率。作者证明，在论文设定的模型中，如果给定同一道任务的条件后两次运行相互独立，就可以用这个概率和单次成功率的关系识别任务内风险如何变化。给编码 Agent 做评测时，可以保留任务 ID 和每次运行的结果，让后续分析能把同题的多次运行配对。</p>

<p lang="en">Running the same task twice gives evaluators another quantity to measure: the probability that both runs succeed. The authors show that, within their model, the relationship between joint and single-run success identifies how the within-task hazard changes, provided runs are independent conditional on the task. For a coding-agent evaluation, keeping task IDs and individual run outcomes makes it possible to pair repeated runs later.</p>
