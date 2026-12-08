---
category: "coding"
summaryEn: "claude-16gb delays MCP startup until a tool is called and offers separate systemd controls for memory-heavy builds and concurrent jobs."
summaryZh: "claude-16gb 让 MCP 服务等到工具实际被调用才启动，也用 systemd 分别处理构建进程抢内存和多个任务叠加的压力。"
tags: ["linux", "claude-code", "mcp", "systemd"]
titleEn: "Running multiple Claude Code sessions on 16 GB? Start MCP servers on demand"
titleZh: "16 GB Linux 笔记本跑多个 Claude Code 会话，让 MCP 服务按需启动"
type: "insights"
version: "claude-16gb README, Linux with systemd for memory controls, 2026-12-08"
verified: "2026-12-08"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-08T20:04:04+08:00"
sources: [{"title": "Show HN: Claude-16gb, run several Claude Code sessions on a 16 GB Linux laptop", "url": "https://github.com/https-shubhamsahu/claude-16gb"}]
---
<p lang="zh-CN">在 16 GB 的 Linux 笔记本上同时开几个 Claude Code 会话时，Shubham Sahu 的 <code>claude-16gb</code> 把 MCP 服务的启动推迟到第一次实际调用工具。仓库 README 说明，<code>mcp-lazy</code> 先用缓存回答初始化和工具列表请求。这样，只列出了工具却没用到它的会话，可以省下启动对应服务的开销。</p>

<p lang="en">When several Claude Code sessions share a 16 GB Linux laptop, Shubham Sahu’s <code>claude-16gb</code> defers starting an MCP server until a session actually calls one of its tools. The README says <code>mcp-lazy</code> answers initialization and tool-list requests from a cache. A session that only lists the tools can avoid starting the server behind them.</p>

<p lang="zh-CN">如果内存主要被 Gradle 等构建进程占用，可以先看 <code>capped</code>。它用 systemd 给单次构建设独立的内存上限。如果压力来自多个任务叠加，<code>ram-watch</code> 则在达到阈值时暂停任务。按 README 所述，它先暂停空闲最久的 Claude Code 会话，再轮到模拟器和负载最重的构建。</p>

<p lang="en">If a build process such as Gradle is taking most of the memory, start with <code>capped</code>. It uses systemd to give a build its own memory limit. For pressure from several jobs at once, <code>ram-watch</code> pauses work when memory reaches a threshold. The README puts the longest-idle Claude Code session first, followed by the emulator and then the heaviest build.</p>

<p lang="zh-CN">构建限额和内存监控都依赖 Linux 上的 systemd。本文依据项目文档，未运行脚本。README 摘录未给出实测数值，能省下多少内存仍取决于本机配置和工作负载。<a href="https://github.com/https-shubhamsahu/claude-16gb">claude-16gb 项目仓库</a></p>

<p lang="en">Build limits and memory monitoring both depend on systemd on Linux. This write-up is based on the project documentation without running the scripts. The available README excerpt gives no measured savings, so the memory you recover will depend on your setup and workload. <a href="https://github.com/https-shubhamsahu/claude-16gb">claude-16gb repository</a></p>
