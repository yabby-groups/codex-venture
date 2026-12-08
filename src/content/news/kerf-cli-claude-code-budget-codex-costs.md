---
category: "coding"
summaryEn: "Kerf estimates spending from both CLIs’ local session logs. Its README documents live status and tool-call blocking for Claude Code."
summaryZh: "Kerf 从两套 CLI 的本地会话日志估算费用。README 还为 Claude Code 列出了状态栏显示和到限后的工具调用拦截。"
tags: ["kerf-cli", "claude-code", "codex-cli", "usage-costs"]
titleEn: "Kerf estimates Codex CLI costs and blocks Claude Code tool calls at a limit"
titleZh: "Kerf 能估算 Codex CLI 花费，也能在 Claude Code 达到预算时拦截工具调用"
type: "insights"
version: "Claude Code and Codex CLI scope in project README"
verified: "2026-12-08"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-08T16:04:18+08:00"
sources: [{"title": "Show HN: Run time cost enforcement for AI coding agents – Claude Code and Codex", "url": "https://github.com/dhanushkumarsivaji/kerf-cli"}]
---
<p lang="zh-CN">用 Kerf 跑长任务前，先看两套 CLI 各自支持什么。Dhanush Kumar Sivaji 的项目 README 说，Kerf 从 Claude Code 和 Codex CLI 已经写到本地的会话日志里逐条估算费用。对 Codex CLI，文档明确写到的是基于日志的费用统计。Claude Code 还能在状态栏显示当前估算值，并在达到设定上限时拦截后续工具调用。</p>

<p lang="en">Kerf’s role in a long coding task depends on which CLI you use. Dhanush Kumar Sivaji’s README says it prices messages from existing local session logs for both Claude Code and Codex CLI. For Codex CLI, the documented feature is log-based cost reporting. Claude Code also gets a live status-line estimate and a block on subsequent tool calls once the configured limit is reached.</p>

<p lang="zh-CN">要回看某次 Codex CLI 任务的估算花费，可以从 Kerf 的日志统计入手。想在 Claude Code 里设限，文档描述的拦截对象是工具调用。核对实际扣款看供应商账单，确认订阅还剩多少额度看对应产品的用量页面。本文依据项目文档，未测试估价或拦截行为。<a href="https://github.com/dhanushkumarsivaji/kerf-cli">Kerf 项目仓库</a></p>

<p lang="en">Use Kerf’s log-based reporting to review the estimated cost of a Codex CLI task. If you set a limit for Claude Code, the documented enforcement point is the tool call. For actual charges, check the provider’s bill. For remaining subscription allowance, check the product’s usage page. This write-up draws on the project documentation without testing pricing or enforcement. <a href="https://github.com/dhanushkumarsivaji/kerf-cli">Kerf repository</a></p>
