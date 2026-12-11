---
category: "open-source"
summaryEn: "Relay’s README describes a Claude Code handoff that pairs a Git branch with task history. Each participant sets up Relay in the project and keeps a listener running in their own clone."
summaryZh: "Relay 的文档描述了一种带着 Git 分支和任务历史换人继续跑的方式。参与者要在项目里接入 Relay，并在各自的仓库克隆中保持监听。"
tags: ["relay", "claude-code", "git"]
titleEn: "Relay uses a Git branch and task history to hand off Claude Code work"
titleZh: "Relay 用 Git 分支和任务历史交接 Claude Code 任务"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-11T08:16:16+08:00"
sources: [{"title": "odahleh/relay", "url": "https://github.com/odahleh/relay"}]
---
<p lang="zh-CN">odahleh 的开源项目 Relay 把一个 Claude Code 任务交给队友轮流执行。仓库创建于 2026 年 12 月 9 日（UTC），采用 MIT 许可证。按作者在 README 中描述的设计，Relay 启动任务时会创建 Git 分支，下一位队友用自己的账户接着跑，并带上此前的完整任务历史。</p>

<p lang="en">Relay, an open-source project by odahleh, is designed to let teammates take turns running a Claude Code task. The MIT-licensed repository was created on December 9, 2026 (UTC). In the workflow described in the README, Relay creates a Git branch when a task starts, and the next teammate picks it up under their own account with the full task history.</p>

<p lang="zh-CN">按快速入门，每位参与者都要在项目中注册 Relay 的 MCP 服务，并在自己的仓库克隆中保持监听。任务启动后，正在监听的队友会自动加入。文档列出的前置工具是 uv 和 Git，使用 GitHub 线程还需要已登录的 gh CLI。本文基于仓库文档，未运行双人接力。现有资料也没有说明交接时历史具体包含哪些数据，或凭证如何隔离。<a href="https://github.com/odahleh/relay">Relay 项目与快速入门</a></p>

<p lang="en">The quickstart calls for each participant to register Relay’s MCP server in the project and keep a listener running in their own clone. Teammates with active listeners join automatically when a task starts. Setup requires uv and Git, plus an authenticated gh CLI for GitHub threads. This account is based on the repository documentation. The two-person handoff hasn’t been tested for this article, and the available docs leave the exact contents of the transferred history and credential isolation unspecified. <a href="https://github.com/odahleh/relay">Relay repository and quickstart</a></p>
