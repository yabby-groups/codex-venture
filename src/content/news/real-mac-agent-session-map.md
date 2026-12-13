---
category: "agents"
summaryEn: "Real puts Claude Code and Codex sessions on one map on Apple silicon Macs. Quitting the app stops Codex sessions until you reopen them."
summaryZh: "Real 把 Claude Code 和 Codex 会话集中到一张状态图上。退出应用时，Codex 会话会停下来，重新打开后才继续。"
tags: ["real", "macos", "coding-agents"]
titleEn: "Real shows which coding agent sessions need you on a Mac"
titleZh: "Real 在 Mac 上标出哪些编码 Agent 会话正等你处理"
type: "open-source"
version: "Apple silicon, macOS 13.3 or later"
verified: "2026-12-13"
status: "current"
tested: false
project: "ad2aa1fe7b508db28578c6976afbae4ec8bb12aca6105355e5532e9895fcb202"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-13T08:01:00+08:00"
sources: [{"title": "RazinAleksandr/real-app", "url": "https://github.com/RazinAleksandr/real-app"}]
---
<p lang="zh-CN">同时开着几条 Claude Code 和 Codex 会话时，Real 想解决的是你该先回哪一条。Aleksandr Razin 的项目简介描述了一张实时会话状态图，用来查看哪些会话正等你处理。这款独立维护的免费开源应用要求 Apple 芯片和 macOS 13.3 或更高版本。</p>

<p lang="en">When several Claude Code and Codex sessions are open, Real is designed to show which one needs your attention first. Aleksandr Razin’s project description lists a live session map for seeing which sessions are waiting on you. The free, independently maintained open-source app requires Apple silicon and macOS 13.3 or later.</p>

<p lang="zh-CN">如果你习惯留着 Codex 任务跑完再回来，退出应用这一步值得留意。按 README，退出 Real 会让 Codex 会话停下来，重新打开该会话后才会继续。README 也列出一项编辑器限制：目前无法在 VS Code 中打开这些 Codex 会话。本文依据项目文档，未运行应用。<a href="https://github.com/RazinAleksandr/real-app">Real 项目仓库与安装说明</a></p>

<p lang="en">If you leave Codex working while you step away, check what happens when you quit the app. The README says quitting Real stops Codex sessions, which resume when you reopen them. It also lists an editor limitation: those Codex chats cannot currently be opened in VS Code. This write-up is based on the project documentation, and we did not run the app. <a href="https://github.com/RazinAleksandr/real-app">Real repository and installation instructions</a></p>
