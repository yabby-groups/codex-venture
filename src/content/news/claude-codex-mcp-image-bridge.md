---
category: "coding"
summaryEn: "A local MCP bridge proposes sending image requests from Claude to a signed-in Codex installation. Its README spells out the platform and login requirements."
summaryZh: "一个本地 MCP 桥接项目提出把 Claude 的配图请求交给已登录的 Codex；README 列出了平台和登录条件。"
tags: ["mcp", "claude", "codex", "image-generation"]
titleEn: "A local bridge lets Claude hand image requests to Codex"
titleZh: "让 Claude 把配图请求交给 Codex：一个本地桥接项目"
type: "insights"
version: "README as retrieved 2026-12-18"
verified: "2026-12-18"
status: "current"
tested: false
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-18T16:09:50+08:00"
sources: [{"title": "Claude × Codex: an MCP server that lets Claude draw via the Codex desktop app", "url": "https://github.com/x0doit/claude-codex-mcp"}]
---
<p lang="zh-CN">在 Claude 会话里需要一张配图时，<a href="https://github.com/x0doit/claude-codex-mcp">Claude × Codex MCP</a> 的思路是把请求交给本机已登录的 Codex。项目 README 将它描述为连接 Claude Code、Claude Desktop 等 MCP 客户端与 Codex 的桥接服务，列出的用途包括生成图片、透明贴纸和 GIF/APNG 动画，也包括征求第二意见和委派任务。</p>

<p lang="en">When a Claude session needs an image, <a href="https://github.com/x0doit/claude-codex-mcp">Claude × Codex MCP</a> proposes handing the request to a signed-in local Codex installation. The project README describes a bridge between MCP clients such as Claude Code and Claude Desktop and Codex, with uses including images, transparent stickers, GIF/APNG animations, second opinions and delegated tasks.</p>

<p lang="zh-CN">按项目说明，桥接服务通过本地管道或 socket 与 Codex 桌面应用通信；没有桌面应用时也可使用 Codex CLI。它支持 Windows 10/11、macOS 和 Linux，需要 Node.js 18 或更新版本以及登录了 ChatGPT 账户的 Codex。项目称使用已有的 ChatGPT 账户付费，具体费用和额度应以账户条件为准。这是一项基于 README 的项目发现，编辑部未运行或验证生成效果。</p>

<p lang="en">According to the project, the bridge communicates with the Codex desktop app through a local pipe or socket; Codex CLI is an alternative when the desktop app is unavailable. It supports Windows 10/11, macOS and Linux, and requires Node.js 18 or later and Codex signed in with a ChatGPT account. The project says usage is paid through that account; actual charges and limits depend on the account’s terms. This assessment is based on the README; we have not run the bridge or verified its output.</p>
