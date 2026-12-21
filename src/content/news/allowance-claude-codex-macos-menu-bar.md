---
category: "coding"
summaryEn: "Allowance puts session and weekly Claude Code and Codex usage in the macOS menu bar, with a documented safeguard for an existing Claude Code status line."
summaryZh: "Allowance 将 Claude Code 和 Codex 的会话及每周额度放进 macOS 菜单栏，并说明如何处理已有的 Claude Code 状态栏。"
tags: ["macos", "claude-code", "codex"]
titleEn: "Allowance puts Claude Code and Codex limits in the Mac menu bar"
titleZh: "Allowance 把 Claude Code 和 Codex 额度放进 Mac 菜单栏"
type: "insights"
version: "README verified 2026-12-21"
verified: "2026-12-21"
status: "current"
tested: false
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-21T16:07:17+08:00"
sources: [{"title": "Show HN: Allowance – Claude Code and Codex limits without touching credentials", "url": "https://github.com/simoneamico-ux-dev/allowance"}]
---
<p lang="zh-CN">在 Mac 上同时使用 Claude Code 和 Codex 时，<a href="https://github.com/simoneamico-ux-dev/allowance">Allowance</a> 试图让额度信息留在菜单栏：上方显示会话额度，下方显示每周额度，接近限制的最后十分之一时进度条会变色。项目由 Simone Amico 开发，要求 macOS 15 或更新版本，以及已登录的 Claude Code、Codex 或两者。</p>

<p lang="en">For people using Claude Code and Codex on a Mac, <a href="https://github.com/simoneamico-ux-dev/allowance">Allowance</a> puts usage information in the menu bar: the session limit appears above the weekly limit, and a bar changes color in the last tenth of a limit. The project, by Simone Amico, requires macOS 15 or later and a signed-in Claude Code or Codex installation, or both.</p>

<p lang="zh-CN">README 称，Allowance 只在 Claude Code 尚无状态栏时添加自己的状态栏，并提供卸载入口。项目通过 DMG 安装；上述行为来自项目文档，编辑部未运行测试。</p>

<p lang="en">According to the README, Allowance adds its own Claude Code status line only when one is not already configured, and provides an uninstall option. The app is distributed as a DMG. These details come from the project documentation; we did not run the app.</p>
