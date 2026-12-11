---
category: "agents"
summaryEn: "Hermitbox’s hosted demo shows the agent’s tool calls live. Access goes to whoever holds the URL, and the sandbox has a seven-day maximum lifetime."
summaryZh: "Hermitbox 的托管演示能实时查看 Agent 的调用。链接本身就是访问凭据，实例总寿命最多七天。"
tags: ["hermitbox", "linux", "mcp"]
titleEn: "Hermitbox gives your agent a Linux sandbox for one-off jobs"
titleZh: "Hermitbox 给 Agent 一个到期自动回收的 Linux 沙箱"
type: "insights"
version: "Hosted demo, verified 2026-12-10"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-11T12:07:47+08:00"
sources: [{"title": "Show HN: Paste one URL into Claude Code and it gets its own Linux machine", "url": "https://mcp.hermitbox.dev/"}]
---
<p lang="zh-CN">给 Agent 一份非敏感文件，让它在 Linux 里做一次格式转换，可以用 Hermitbox 的托管演示。项目页说明，Claude、Cursor 或 VS Code 可以通过 MCP URL 把命令和文件操作交给沙箱，网页会实时列出工具调用。任何拿到这个 URL 的人都能使用该沙箱，项目方建议像保管密码一样保管它。</p>

<p lang="en">Hermitbox’s hosted demo gives an agent a temporary Linux environment for a job such as converting a non-sensitive file. The project page says Claude, Cursor, and VS Code can send commands and file operations to the sandbox over an MCP URL, with tool calls appearing live on the page. Anyone holding that URL can use the sandbox, so the project advises treating it like a password.</p>

<p lang="zh-CN">托管演示在最后一次调用后保留 24 小时，总寿命最多七天。把要留的产物在到期前取回。如果任务需要由自己管理运行环境，项目页也提供自托管入口。本文依据项目页面，未启动沙箱。<a href="https://mcp.hermitbox.dev/">Hermitbox 项目页</a></p>

<p lang="en">The hosted demo lasts 24 hours after the last tool call, up to seven days in total. Retrieve any output you want to keep before it expires. The project page also points to a self-hosted option if you need to run the environment on infrastructure you control. This overview is based on the project page, without starting a sandbox. <a href="https://mcp.hermitbox.dev/">Hermitbox project page</a></p>
