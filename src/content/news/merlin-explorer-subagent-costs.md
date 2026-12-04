---
category: "coding"
summaryEn: "Merlin Explorer maps main sessions and subagents from Claude Code, Codex and Pi, so you can trace a costly run back to a branch."
summaryZh: "Merlin Explorer 读取 Claude Code、Codex 和 Pi 的本机会话，把主会话和子 Agent 放在同一张图里，方便追查一次任务的开销。"
tags: ["merlin", "token-usage", "coding-agents"]
titleEn: "Trace a coding agent’s costs back to the branch that spent them"
titleZh: "编码任务用量偏高？沿会话分叉查开销"
type: "insights"
version: "Claude Code, Codex and Pi support documented as of 2026-12-04"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-05T04:02:02+08:00"
sources: [{"title": "Show HN: Merlin – An X-ray for Claude/codex/pi sessions (subagents, forks, cost)", "url": "https://merlin.dev/"}]
---
<p lang="zh-CN">一次并行编码任务花了多少 token，和哪条支线花得最多，是两个不同的问题。Merlin Explorer 的项目页把主会话、子 Agent、会话分叉和上下文压缩画在同一张图上。上下文压缩会把较长的历史收拢成更短的内容，在图上标出这个节点，方便回看它前后的会话结构。工具读取本机的 Claude Code、Codex 和 Pi 会话，并展示包括子 Agent 在内的会话成本。<a href="https://merlin.dev/">Merlin Explorer 项目页</a></p>

<p lang="en">A token total tells you what a parallel coding job consumed. Merlin Explorer gives you a place to look for which branch did the spending. The project page maps the main session, subagents, forks and compaction, the point where a long context is condensed. It reads local sessions from Claude Code, Codex and Pi and shows session costs, including subagents. <a href="https://merlin.dev/">Merlin Explorer project page</a></p>

<p lang="zh-CN">复盘一笔异常开销时，可以先看高成本落在主会话还是某个子任务，再顺着分叉找要细看的会话。按项目方说明，界面在本机回环地址 127.0.0.1:7433 提供服务，会话记录留在本机，程序启动时及之后每四小时会向 GitHub 检查更新。本文依据项目页，未运行工具或核对计费数字。</p>

<p lang="en">For an unexpectedly expensive run, start by checking whether the cost sits in the main session or a subtask, then follow the fork to the session you want to inspect. The project says the interface is served on the loopback address 127.0.0.1:7433 and session records stay on the machine. The program checks GitHub for updates on startup and every four hours. This write-up is based on the project page, without running the tool or checking its cost figures against a bill.</p>
