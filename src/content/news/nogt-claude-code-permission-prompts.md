---
category: "agents"
summaryEn: "nogt puts existing Terminal.app and PowerShell sessions in a browser, where you can read the pending permission prompt and check the repository diff."
summaryZh: "nogt 把现有的 Terminal.app 和 PowerShell 会话带到浏览器里。用手机找到等待中的任务后，可以先看权限提示和代码改动。"
tags: ["nogt", "claude-code", "self-hosting"]
titleEn: "Find the Claude Code session waiting for your approval from your phone"
titleZh: "哪台机器上的 Claude Code 正在等确认？用手机找到那次会话"
type: "insights"
version: "Terminal.app on macOS and PowerShell on Windows"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-06T08:04:32+08:00"
sources: [{"title": "Show HN: Nogt – Self-hosted remote control for Claude Code", "url": "https://github.com/ncuria/nogt"}]
---
<p lang="zh-CN">离开电脑后，想知道哪台机器上的 Claude Code 正在等你确认，可以在手机浏览器里看 nogt 的会话列表。Nick Curia 的项目 README 展示了按状态分组的会话和实时终端画面。点进等待中的会话，可以阅读权限提示，再查看 Git diff 了解仓库里已经发生的改动，据此决定是否回应。<a href="https://github.com/ncuria/nogt">nogt 项目</a></p>

<p lang="en">When you’re away from your desk, nogt’s browser view lets you find which machine has a Claude Code session waiting for approval. Nick Curia’s project README shows sessions grouped by status and a live terminal view. Open the waiting session to read the permission prompt, then check the Git diff for changes already made in the repository before deciding whether to respond. <a href="https://github.com/ncuria/nogt">nogt project</a></p>

<p lang="zh-CN">接入前先看终端和网络。README 写明，nogt 对接 macOS 的 Terminal.app 和 Windows 的 PowerShell，能读取现有会话并向终端输入。浏览器与运行会话的机器通过局域网、Tailscale 或 WireGuard 网络连接，项目说明无需云中继。本文依据项目文档，未测试跨设备连接。</p>

<p lang="en">Check your terminal and network before trying it. The README lists Terminal.app on macOS and PowerShell on Windows, with support for reading existing sessions and sending input back to the terminal. The browser and host connect over a LAN, Tailscale, or WireGuard, with no cloud relay required according to the project. We reviewed the documentation without testing a connection between devices.</p>
