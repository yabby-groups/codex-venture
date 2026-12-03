---
category: "coding"
summaryEn: "A disposable demo lets developers inspect how mpt-workflow records acceptance and asks for one-time human approval before a local commit."
summaryZh: "mpt-workflow 提供可丢弃的演示工作区，方便开发者查看验收依据如何记录，以及人工审批如何接在本地提交之前。"
tags: ["git", "coding-agents", "mpt-workflow"]
titleEn: "mpt-workflow asks for human approval after agents finish the work"
titleZh: "多个 Agent 做完了，mpt-workflow 把提交留给人审批"
type: "open-source"
version: "1.x"
verified: "2026-12-04"
status: "current"
tested: false
project: "f7dd5fc403da9579091fd456bcaae5a94ecd3fca7074aaeb4c806da4f4f10ef6"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-04T02:00:11+08:00"
sources: [{"title": "Ye-Yu-Mo/mpt-workflow", "url": "https://github.com/Ye-Yu-Mo/mpt-workflow"}]
---
<p lang="zh-CN">几个编程 Agent 都说任务做完时，mpt-workflow 在验收和本地 Git 提交之间留了一次人工确认。按维护者 Ye-Yu-Mo 的说明，工具把计划、待办、实现、验收和提交放进同一套本地流程，记录验收依据，并为提交设置一次性人工审批。流程到本地 commit 为止。</p>

<p lang="en">When several coding agents report that their work is done, mpt-workflow puts a human approval between acceptance and the local Git commit. According to maintainer Ye-Yu-Mo, the tool tracks planning, tasks, implementation, acceptance, and commit in one local workflow. It records evidence for acceptance and calls for one-time human approval at the commit stage. The workflow ends at the local commit.</p>

<p lang="zh-CN">仓库附带一个可丢弃的演示工作区。想判断这道确认是否适合自己的项目，可以先看演示里的验收记录能否提供足够信息，让你决定是否批准接下来的提交。项目采用 MIT 许可，要求 Node.js 22 或更新版本和 Git，文档列出的环境是 macOS、Linux 和 WSL2。本文依据项目文档，未运行演示，也未验证直接执行 <code>git commit</code> 时的行为。<a href="https://github.com/Ye-Yu-Mo/mpt-workflow">项目文档与演示入口</a></p>

<p lang="en">The repository includes a disposable demo workspace. To see whether this approval step fits your project, check whether the demo’s acceptance record gives you enough information to approve the next commit. The MIT-licensed project requires Node.js 22 or later and Git, and its docs list macOS, Linux, and WSL2. This account is based on the project docs. Codex Venture did not run the demo or verify what happens when you invoke <code>git commit</code> directly. <a href="https://github.com/Ye-Yu-Mo/mpt-workflow">Project docs and demo</a></p>
