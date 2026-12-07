---
category: "open-source"
summaryEn: "The MIT-licensed llmbill reads local logs from both coding agents and groups usage by project and session, giving you a starting point for investigating high token use."
summaryZh: "采用 MIT 许可证的 llmbill 读取两款编码 Agent 的本地日志，按项目和会话整理用量，方便追查哪些任务消耗最多。"
tags: ["llmbill", "claude-code", "codex", "token-usage"]
titleEn: "llmbill puts Claude Code and Codex session usage in one report"
titleZh: "llmbill 把 Claude Code 和 Codex 的会话用量放进同一份报表"
type: "open-source"
version: "项目 README，2026-12-07 批次 / Project README, 2026-12-07 batch"
verified: "2026-12-07"
status: "current"
tested: false
project: "bb521265f4cc79c9f31a4afbb41bc781af73f07a9bdd5b4eea79a76ad074d3cf"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-07T22:00:46+08:00"
sources: [{"title": "farryq/llmbill", "url": "https://github.com/farryq/llmbill"}]
---
<p lang="zh-CN">想找出哪些编码任务用掉最多 token，可以先从会话查起。按 llmbill 的 README，它读取 Claude Code 的 ~/.claude/projects 和 Codex 的 ~/.codex/sessions 中的 JSONL 日志，按项目汇总用量、列出估算费用最高的会话，还能查看提示词缓存命中率，也就是有多少输入可以复用已有缓存。<a href="https://github.com/farryq/llmbill">项目仓库</a></p>

<p lang="en">If you want to find which coding tasks use the most tokens, start with individual sessions. According to llmbill’s README, it reads JSONL logs from Claude Code’s ~/.claude/projects and Codex’s ~/.codex/sessions, breaks usage down by project, and surfaces the sessions with the highest estimated cost. It also reports the prompt-cache hit rate, which shows how much input can reuse an existing cache. <a href="https://github.com/farryq/llmbill">Project repository</a></p>

<p lang="zh-CN">项目文档给出了查看最近七天用量和导出最近三十天 HTML 报表的示例，标注需要 Node.js 20 或更新版本。维护者称分析在本地完成。本文依据项目文档，未运行工具或核对计价。报表金额可用来排查高用量会话，订阅实付金额以账单为准。</p>

<p lang="en">The README shows how to review the last seven days or export a 30-day HTML report and lists Node.js 20 or later as a requirement. The maintainers say the analysis runs locally. This write-up is based on the documentation, without a test run or pricing verification. Use the report to investigate high-usage sessions and your subscription invoice to check what you paid.</p>
