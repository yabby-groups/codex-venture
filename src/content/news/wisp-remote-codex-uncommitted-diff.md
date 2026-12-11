---
category: "coding"
summaryEn: "Wisp documents a handoff that sends an uncommitted diff from Claude Code on a laptop to Codex on a remote machine and returns the reply to the original thread."
summaryZh: "Wisp 官网展示了怎样把笔记本上 Claude Code 的未提交改动交给远端 Codex，再把回复送回原线程。"
tags: ["wisp", "codex", "claude-code"]
titleEn: "How Wisp hands an uncommitted diff to Codex on another machine"
titleZh: "Wisp 怎样把未提交的改动交给远端 Codex"
type: "insights"
version: "macOS and Linux project documentation, 2026-12-11"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-11T20:03:38+08:00"
sources: [{"title": "Show HN: Wisp – Run Claude Code and Codex Across Machines over Iroh P2P", "url": "https://wisp.binal.pub/"}]
---
<p lang="zh-CN">笔记本上的 Claude Code 改到一半，远端的 Codex 也可以接手看这份未提交的差异。Wisp 官网展示的交接从笔记本上的原线程发起：Wisp 在远端启动 Codex，把当前 diff 附过去，再把 Codex 的回复送回原线程。文档称，每个会话都有一座作用范围限于该线程的 MCP 桥，用来连接参与交接的工具。<a href="https://wisp.binal.pub/">Wisp 官网</a></p>

<p lang="en">When Claude Code is halfway through a patch on your laptop, Codex on a remote server can take a look at the uncommitted diff. In the handoff Wisp describes, you start from the original thread on your laptop. Wisp launches Codex on the remote machine with the current diff attached, then routes its reply back to that same thread. The project says each session gets a thread-scoped MCP bridge, which connects the tools involved in the handoff. <a href="https://wisp.binal.pub/">Wisp project site</a></p>

<p lang="zh-CN">如果复核只需要看这次改了哪些行，diff 就是合适的交接材料。若复核还要读取其他文件或运行测试，就得另行确认远端具备哪些文件和环境。Wisp 官网列出 macOS 和 Linux 支持，说明开发者自带 CLI 和订阅，会话界面使用本地 SQLite，远端访问使用 Iroh。本篇依据官网文档，未运行这套交接。</p>

<p lang="en">A diff is enough to hand off a review of the changed lines. If the reviewer needs to read other files or run tests, check what files and environment are available on the remote machine. Wisp lists macOS and Linux support and expects developers to bring their own CLIs and subscriptions. Its interface uses local SQLite storage, and remote access runs over Iroh. This account follows the project documentation. We did not run the handoff.</p>
