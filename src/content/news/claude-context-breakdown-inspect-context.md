---
category: "coding"
summaryEn: "A segmented bar lets you inspect individual items in Claude Code’s context and decide which file read or project instruction to revisit."
summaryZh: "提示框上方的进度条可以逐项打开，帮你定位该缩小哪次文件读取，或检查哪段项目指令。"
tags: ["claude-code", "context-window", "developer-tools"]
titleEn: "See which text is filling your Claude Code context"
titleZh: "Claude Code 的上下文被什么占满？点开进度条看原文"
type: "insights"
version: "Claude Code 2.1.287+"
verified: "2026-12-08"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-08T16:04:18+08:00"
sources: [{"title": "Show HN: Claude Context Breakdown – /context on steroids", "url": "https://github.com/chapati23/claude-context-breakdown"}]
---
<p lang="zh-CN">Claude Code 的上下文很快就占满时，可以从提示框上方的进度条追到具体是哪一段文本。按照 claude-context-breakdown 的 README，进度条按类别划分。先点开占用较大的区段，再选中其中一项，就能读到模型收到的文本。</p>

<p lang="en">When a Claude Code session fills up quickly, claude-context-breakdown lets you trace the space back to individual pieces of text. The project README describes a segmented bar above the prompt. Open a large segment, then select an item to read the text the model received.</p>

<p lang="zh-CN">如果大头是一条文件读取结果，下次可以把读取范围缩到相关部分。如果项目指令占用较多，可以先检查哪些说明需要每次加载。README 列出的适用范围是 Claude Code 2.1.287 或更新版本，覆盖终端和桌面应用中的本地会话。本文依据项目文档，未运行验证。<a href="https://github.com/chapati23/claude-context-breakdown">项目仓库</a></p>

<p lang="en">If a single file read takes up much of the window, narrow the next read to the relevant section. If project instructions account for much of the space, check which instructions need to load every time. The README specifies Claude Code 2.1.287 or later and covers terminal sessions and local sessions in the desktop app. This write-up is based on the project documentation, without a runtime test. <a href="https://github.com/chapati23/claude-context-breakdown">Project repository</a></p>
