---
category: "coding"
summaryEn: "Somnia’s README describes how the tool carries rules into fresh coding sessions and saves the original wording locally. The demo’s automation requires hooks in Claude Code and Codex."
summaryZh: "Somnia 的文档展示了如何把口头交代的仓库约定带进新会话，并在本地保留原句。Claude Code 和 Codex 用户要启用 hooks 才能用上演示里的自动行为。"
tags: ["somnia", "coding-agents", "agent-memory"]
titleEn: "Somnia saves the quote behind each project rule"
titleZh: "Somnia 把项目约定和对话原句一起留下"
type: "insights"
version: "Project README reviewed 2026-12-09"
verified: "2026-12-10"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-10T04:00:38+08:00"
sources: [{"title": "Show HN: Somnia, local-first memory for AI coding agents", "url": "https://github.com/Cliping2077/somnia"}]
---
<p lang="zh-CN">上周在对话里交代过「别手改生成文件」，下周开个新会话，这条约定还能接着用吗？Cliping2077 在 Somnia 的 README 里描述了一种做法：从对话里提取项目约定，把约定和对应的原句一起存进电脑上的文件夹，再把约定带入后续会话。想确认这条规则当时是怎么说的，可以回到本地记录核对原句。<a href="https://github.com/Cliping2077/somnia">查看项目 README</a></p>

<p lang="en">If you told your coding agent last week to leave generated files alone, can a fresh session pick up that rule? Cliping2077’s Somnia README describes a tool that extracts project rules from conversations, saves each rule alongside the original quote in a local folder, and brings the rule into later sessions. The saved quote gives you a way to check what you actually said. <a href="https://github.com/Cliping2077/somnia">Read the project README</a></p>

<p lang="zh-CN">Somnia 需要 Node.js 22 或更新版本。按文档，Claude Code 和 Codex 用户需要启用 hooks，也就是让宿主在指定事件发生时调用 Somnia，才能获得演示里的自动行为。README 列出了离线测试和用合成对话做的评估。本文依据文档写作，未运行工具，真实会话里能否稳定提取并带回约定仍待验证。</p>

<p lang="en">Somnia requires Node.js 22 or later. For the automated behavior shown in the demo, the README says Claude Code and Codex users need to enable hooks, which let the host call Somnia when certain events occur. The README lists an offline test suite and an evaluation using synthetic conversations. We reviewed the documentation without running Somnia, so how reliably it captures and carries rules across real sessions remains unverified here.</p>
