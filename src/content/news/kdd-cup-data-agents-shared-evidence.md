---
category: "agents"
summaryEn: "A study of the top ten KDD Cup 2026 submissions shows why the evidence behind each answer matters when several data agents agree."
summaryZh: "一项针对 KDD Cup 2026 前十队代码的研究指出，多路答案可能继承同一个证据错误。保留中间产物的来源，有助于判断几路结果是否真能互相复核。"
tags: ["data-agents", "provenance", "kdd-cup"]
titleEn: "When data agents agree, check whether they shared the same evidence"
titleZh: "数据 Agent 算出同一个数，先查它们是否共用了证据"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-30T05:03:08+08:00"
sources: [{"title": "A Design Space for Data Agents: Insights from KDD Cup 2026", "url": "https://arxiv.org/abs/2611.28970"}]
---
<p lang="zh-CN">两个数据 Agent 算出同一个数，可能是因为它们共用了同一份有误的中间结果。Boyan Li 等人在 11 月 21 日提交的预印本中分析了 KDD Cup 2026 复杂数据分析赛前十队的最终代码，归纳出保存可复用中间产物及其来源等做法，并指出多路候选答案可能沿着共享的证据继承同一个错误。<a href="https://arxiv.org/abs/2611.28970">论文</a></p>

<p lang="en">Two data agents can arrive at the same number because they reused the same faulty intermediate result. In a preprint submitted November 21, Boyan Li and colleagues examined the final code from the top ten teams in the KDD Cup 2026 competition for complex data analysis. They identified practices such as retaining reusable intermediate results and their provenance, and pointed out how candidate answers can inherit the same error from shared evidence. <a href="https://arxiv.org/abs/2611.28970">Paper</a></p>

<p lang="zh-CN">如果团队打算给分析流程加一道投票，可以先给各路答案留下源表、筛选条件和中间结果的引用。假如两路答案都取自同一张筛选后的表，就先回查那次筛选，或另找证据复核。论文依据的是竞赛代码观察，这些做法对任务正确率的影响还有待受控实验检验。</p>

<p lang="en">Before adding a vote to an analysis workflow, keep references to the source tables, filters, and intermediate results behind each answer. If two answers draw on the same filtered table, check that filter or seek independent evidence. The paper draws on observations of competition code, and the effect of these practices on task correctness remains a question for controlled experiments.</p>
