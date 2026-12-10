---
category: "coding"
summaryEn: "Step through file diffs from a local Claude Code session, then export an offline replay if a teammate needs to see the sequence."
summaryZh: "从本地 Claude Code 会话逐步查看文件差异。需要队友一起复盘时，还能导出离线回放。"
tags: ["replaylens", "claude-code", "session-replay"]
titleEn: "Trace a broken file back through a Claude Code session with ReplayLens"
titleZh: "Claude Code 把文件改坏了，用 ReplayLens 倒查是哪一步"
type: "insights"
version: "Claude Code JSONL support documented on 2026-12-10"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-11T00:03:03+08:00"
sources: [{"title": "Show HN: ReplayLens – Local DevTools for Inspecting Claude Code Jsonl Sessions", "url": "https://github.com/sx4im/replaylens"}]
---
<p lang="zh-CN">Claude Code 把文件改坏后，可以用 ReplayLens 从出问题的文件往回查。Saim（sx4im）的项目文档介绍了一个本地查看器，它把 Claude Code 的 JSONL 会话日志排成时间线，让你逐步查看文件差异。找到一处可疑改动时，可以把它和前一步对照，缩小要回头读的日志范围。</p>

<p lang="en">When Claude Code leaves a file broken, ReplayLens lets you work backward from that file. Saim (sx4im) documents a local viewer that turns Claude Code’s JSONL session logs into a timeline with step-by-step file diffs. Once you spot a suspicious edit, you can compare it with the preceding step and narrow down the part of the transcript worth rereading.</p>

<p lang="zh-CN">可以先用内置样例熟悉时间线，再打开自己那次失败会话的 JSONL 文件。要和队友一起复盘时，文档给出了离线 HTML 导出，以及隐藏路径、截断输出的选项。发出前先打开导出文件，检查保留下来的内容。本文依据项目文档，未运行工具。<a href="https://github.com/sx4im/replaylens">ReplayLens 官方仓库</a></p>

<p lang="en">Start with the bundled sample to get familiar with the timeline, then open the JSONL file from your failed session. For a team review, the docs show how to export a standalone HTML replay with options to redact paths and truncate output. Open the exported file and check what it still contains before sharing. This write-up is based on the project docs. We haven’t run the tool. <a href="https://github.com/sx4im/replaylens">Official ReplayLens repository</a></p>
