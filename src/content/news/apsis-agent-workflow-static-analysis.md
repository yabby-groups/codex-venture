---
category: "agents"
summaryEn: "The Apsis research prototype represents agent workflows as graphs and looks for known logic problems in dependencies and shared state before deployment."
summaryZh: "Apsis 研究原型把工作流转换成统一的图，在部署前检查步骤依赖、必填输入和共享状态中的已知错误模式。"
tags: ["agent-workflows", "static-analysis", "shared-state"]
titleEn: "Apsis checks how agent branches pass data and merge state"
titleZh: "Apsis 在部署前检查 Agent 分支怎样传数据、合并状态"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-11-30T05:03:08+08:00"
sources: [{"title": "Automated Safety Analysis for Agentic Workflows", "url": "https://arxiv.org/abs/2611.28469"}]
---
<p lang="zh-CN">两条 Agent 分支同时写入同一份状态时，汇合后的结果取决于写入合并规则。Yanju Chen 等人在 11 月 21 日提交的预印本中介绍了 Apsis。这款静态分析原型把不同框架的工作流代码转换成统一的图，记录步骤之间的数据依赖和共享状态，并标注哪些输入必填、并发写入如何合并。分析器在图中匹配预先定义的错误模式，定位相关步骤。<a href="https://arxiv.org/abs/2611.28469">论文</a></p>

<p lang="en">When two agent branches write to the same state concurrently, the result depends on how those writes are merged. In a preprint submitted November 21, Yanju Chen and colleagues introduce Apsis, a static analysis prototype that translates workflow code from different frameworks into a common graph. The graph records data dependencies and shared state, marks required inputs, and describes how concurrent writes merge. The analyzer matches predefined bug patterns against the graph and locates the relevant steps. <a href="https://arxiv.org/abs/2611.28469">Paper</a></p>

<p lang="zh-CN">作者从 13 个框架的实际问题报告中整理了工作流错误语料。这个数字描述的是语料来源。做部署前代码评审时，可以把论文中的两类信息直接拿来检查自己的流程图。逐条检查到达汇合步骤的路径能否提供必填输入，再找出可能并发写入同一状态的分支，确认它们的写入会怎样合并。</p>

<p lang="en">The authors compiled a collection of workflow bugs from real-world reports spanning 13 frameworks. For a pre-deployment code review, the paper suggests two concrete checks to apply to your own workflow graph. Trace each path into a join to see whether it supplies the required inputs, then identify branches that can write to the same state concurrently and confirm how their writes will merge.</p>
