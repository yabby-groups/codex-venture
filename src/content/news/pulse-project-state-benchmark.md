---
category: "agents"
summaryEn: "PULSE tests whether assistants can track project changes and what different collaborators know. Its findings suggest a regression test for tasks that keep showing up after closure."
summaryZh: "PULSE 用 1,573 道题考查助手能否跟上项目变更和协作者之间的信息差。论文结果给反复出现在周报里的过期待办提供了一种回归测试思路。"
tags: ["pulse", "benchmarks", "project-state"]
titleEn: "PULSE tests why project assistants get tasks wrong even with the right records"
titleZh: "项目资料找齐了，为什么 Agent 还会答错待办状态？"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-11-30T07:16:23+08:00"
sources: [{"title": "Taking the PULSE of Enterprise Workflows: Evaluating Persistent Project-State Understanding", "url": "https://arxiv.org/abs/2611.28374"}]
---
<p lang="zh-CN">PULSE 预印本的作者发现，即使给系统提供基准标定的相关证据，再补一份显式项目状态，答题表现仍能进一步提升。PULSE 从 30 段企业项目历史中构建了 1,573 道题，考查尚未解决的事项、项目状态变化和协作者之间的信息差。检索和信息抽取解释了最大一部分差距，而需要综合项目历史中多处记录的问题，在证据已经给齐时依然难答。<a href="https://arxiv.org/abs/2611.28374">arXiv v1 预印本</a></p>

<p lang="en">The authors of the PULSE preprint found that adding an explicit project state improved answers even when systems already had the benchmark’s reference evidence. PULSE draws 1,573 questions from 30 enterprise project histories, covering unresolved work, changes in project state, and gaps in what collaborators know. Retrieval and extraction accounted for the largest share of the performance gap, while questions that required reconciling records from different points in the project remained difficult with the relevant evidence in hand. <a href="https://arxiv.org/abs/2611.28374">arXiv v1 preprint</a></p>

<p lang="zh-CN">给项目助手写回归题时，可以选一项确认已经关闭的待办，让助手分别按关闭前后的两个日期作答，并指出哪条记录改变了结论。它若在关闭后仍把事项列为待办，就手工提供相关记录再问一遍。若错误依旧，可以再补一份手工整理的项目状态，观察显式状态能否改善这道题的表现。</p>

<p lang="en">For a project assistant regression test, pick a task you know was closed. Ask whether it was open on dates before and after closure, and ask which record changed the answer. If the assistant still lists it as open after closure, supply the relevant records and run the question again. If it still fails, add a hand-curated project state and see whether that improves the answer on this case.</p>
