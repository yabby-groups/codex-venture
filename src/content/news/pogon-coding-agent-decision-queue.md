---
category: "agents"
summaryEn: "Pogon groups command approvals, questions, and repository choices from several coding tasks in one place."
summaryZh: "Pogon 把多个编码任务等着人处理的命令审批、问题和仓库选择集中到一处。"
tags: ["coding-agents", "github", "linear", "pull-requests"]
titleEn: "Pogon puts decisions from multiple coding agents in one queue"
titleZh: "多个编码助手在等你答复，Pogon 把请求排进同一个队列"
type: "insights"
version: "Product site verified 2026-12-03"
verified: "2026-12-04"
status: "current"
tested: false
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-04T12:00:48+08:00"
sources: [{"title": "Show HN: Pogon, a decision queue for Claude Code and Codex agents", "url": "https://pogon.build/"}]
---
<p lang="zh-CN">一个编码助手等你批准命令，另一个等你选仓库。按 Pogon 官网展示，这些请求会出现在同一个跨任务队列里，助手提的问题也会排进来。可以用键盘选择答案，也可以把暂时处理不了的任务延后，等拿到缺的信息再回来。</p>

<p lang="en">One coding agent is waiting for command approval. Another needs you to pick a repository. Pogon’s product demo puts both requests in the same queue, alongside questions from other tasks. You can answer with keyboard shortcuts or snooze a task until you have the information you need.</p>

<p lang="zh-CN">官网展示的流程可以从 GitHub 或 Linear 工单启动 Claude Code 或 Codex。各任务有独立的 Git 工作树和分支，之后可以在任务详情里查看改动、检查结果和拉取请求（PR）。要判断这个队列值不值得试，可以回看一个最近被卡住的工单。若时间花在找哪条会话等你答复，集中队列能省掉这步翻找。若耗时主要在测试和审查，那部分仍要逐个查看 PR 的证据。本文依据官网演示，未运行工作流。<a href="https://pogon.build/">Pogon 官网</a></p>

<p lang="en">The site shows Claude Code or Codex picking up a GitHub or Linear issue, with a separate Git worktree and branch for each task. The task view then brings together the diff, checks, and pull request. To judge whether the queue fits your team, look at a recent stalled issue. If time went into finding the session waiting for an answer, a shared queue can save that search. If testing and review took most of the time, you’ll still need to inspect the evidence on each PR. This write-up is based on the product demo. We did not run the workflow. <a href="https://pogon.build/">Pogon</a></p>
