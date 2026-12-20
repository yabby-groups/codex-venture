---
category: "coding"
summaryEn: "Guise documents separate Claude Code sessions for work and personal accounts, plus directory-based profile selection—with a keychain caveat."
summaryZh: "Guise 展示了如何在不同终端使用工作和个人 Claude Code 账号，也能按目录选择配置；系统钥匙串仍可能共享凭据。"
tags: ["claude-code", "codex", "cli"]
titleEn: "Guise switches CLI accounts between terminals and project directories"
titleZh: "用 Guise 在终端和项目目录之间切换 CLI 账号"
type: "insights"
version: "项目页面，核实于 2026-12-20"
verified: "2026-12-20"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-20T16:05:00+08:00"
sources: [{"title": "Show HN: Guise – A profile switcher for Claude Code, Codex, and other CLI tools", "url": "https://guise.nightmode.dev/"}]
---
<p lang="zh-CN">在两个终端分别启动工作和个人账号，是 <a href="https://guise.nightmode.dev/">Guise</a> 展示的一个用法：它为每个配置选择独立的配置目录，Claude Code 使用 CLAUDE_CONFIG_DIR，Codex 使用 CODEX_HOME。项目还支持把目录绑定到配置，在进入项目目录时自动选择账号。</p>

<p lang="en"><a href="https://guise.nightmode.dev/">Guise</a> shows how to run work and personal accounts in separate terminals: it selects a separate configuration directory for each profile, using CLAUDE_CONFIG_DIR for Claude Code and CODEX_HOME for Codex. It can also bind directories to profiles and select an account as you move between projects.</p>

<p lang="zh-CN">项目页面的 Claude Code 示例先创建 work 和 personal 配置并分别登录，再用 guise exec 启动各自的会话；目录绑定后，可以在 Claude Code 中用 /status 检查当前账号。页面提醒，部分系统钥匙串可能在配置之间共享凭据，因此独立配置目录不一定意味着凭据完全隔离。这是基于项目说明的资料介绍，尚未运行验证。</p>

<p lang="en">The project's Claude Code example creates work and personal profiles, signs in to each, and then starts separate sessions with guise exec. After binding directories, users can check the current account with Claude Code's /status command. The site cautions that some system keychains may share credentials across profiles, so separate configuration directories do not necessarily guarantee credential isolation. This description is based on the project documentation; we have not run it.</p>
