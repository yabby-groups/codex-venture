---
category: "coding"
summaryEn: "Tasklings aims to save and schedule work drawn from coding-agent sessions. Its early macOS build can extract from Claude Code and Codex, but currently reruns tasks only through Claude Code."
summaryZh: "Tasklings 试图把编码代理会话中的做法保存并调度运行。这个早期 macOS 项目可以提取 Claude Code 和 Codex 会话，但目前只能通过 Claude Code 重跑。"
tags: ["tasklings", "claude-code", "codex", "macos"]
titleEn: "Tasklings saves a successful coding-agent session for another run"
titleZh: "把成功的编码代理会话存下来，Tasklings 让任务可以重跑"
type: "insights"
version: "2026-12-20 项目文档及作者说明"
verified: "2026-12-20"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-20T12:06:53+08:00"
sources: [{"title": "Show HN: Tasklings: turn a CC/Codex session that went well into a reusable agent", "url": "https://github.com/sshah03/tasklings"}]
---
<p lang="zh-CN">把一次成功的编码代理会话留下来，下次就不必从头描述同一套任务。Tasklings 作者 sshah03 将项目描述为一个终端会话管理工具：它可以从 Claude Code 或 Codex 会话中提取任务，再保存、运行或调度。项目入口在 <a href="https://github.com/sshah03/tasklings">GitHub</a>。</p>

<p lang="en">A successful coding-agent session can contain instructions worth keeping for the next run. Tasklings author sshah03 describes the project as a terminal session manager that can extract tasks from Claude Code or Codex sessions, then save, run, or schedule them. The project is available on <a href="https://github.com/sshah03/tasklings">GitHub</a>.</p>

<p lang="zh-CN">这个想法有一个关键限制：作者称目前只有 Claude Code 可以重跑保存的任务，Codex 重跑仍在计划中。项目尚处早期，只支持在 macOS 上从源码构建；README 列出的前提包括 Apple Command Line Tools、Rust、Node、tmux、git，以及已登录的 Claude Code。项目采用 Apache 2.0 许可证。以上基于作者说明和项目文档，未经本站运行验证。</p>

<p lang="en">There is an important constraint: the author says saved tasks can currently be rerun only with Claude Code; Codex reruns are still planned. The project is early and builds from source on macOS. Its README lists Apple Command Line Tools, Rust, Node, tmux, git, and a signed-in Claude Code installation as prerequisites. The project is licensed under Apache 2.0. This account is based on the author’s description and project documentation; we have not run it.</p>
