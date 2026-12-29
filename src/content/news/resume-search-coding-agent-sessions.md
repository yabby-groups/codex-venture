---
category: "open-source"
summaryEn: "The open-source terminal tool searches local coding-agent conversations and aims to resume them in their original Git worktrees, with limits on what ordinary search finds."
summaryZh: "开源终端工具 resume 搜索本机编码 Agent 会话，并尝试在原 Git worktree 中继续；普通搜索不包含工具输出。"
tags: ["coding-agents", "git-worktree", "cli"]
titleEn: "Find an old coding-agent session and return to its Git worktree"
titleZh: "找回编码 Agent 的旧会话，回到原来的 Git worktree"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-30T02:00:03+08:00"
sources: [{"title": "ZephyrDeng/resume", "url": "https://github.com/ZephyrDeng/resume"}]
---
<p lang="zh-CN">忘记上次编码任务在哪个分支时，<a href="https://github.com/ZephyrDeng/resume">resume</a> 提供一个终端入口，按关键词搜索本机的旧会话，再在原来的 Git worktree 中继续。项目 README 称它支持 14 种编码 Agent，包括 Codex、Claude Code、Cursor 和 Copilot；即使原 worktree 已删除，也可以继续会话。</p>

<p lang="en">When you forget which branch held a coding task, <a href="https://github.com/ZephyrDeng/resume">resume</a> offers a terminal entry point to search past local sessions by keyword and continue them in their original Git worktree. Its README says it supports 14 coding agents, including Codex, Claude Code, Cursor, and Copilot, and can continue a session even if its original worktree has been deleted.</p>

<p lang="zh-CN">搜索可以匹配标题、路径、分支和对话内容。README 也提醒，普通搜索不包含工具输出；同一目录中运行的两个同类 Agent 会话如果都没有显示 ID，都不会被标为运行中。各 Agent 的会话格式没有公开规范，随版本变化可能影响读取。这是基于项目文档的介绍，尚未运行验证。</p>

<p lang="en">Search can match titles, paths, branches, and conversation text. The README notes that ordinary search excludes tool output; if two sessions from the same agent run in one directory and neither exposes its ID, neither is marked as running. Agent session formats are undocumented and may change between releases. This description is based on the project documentation; we have not run it.</p>
