---
category: "agents"
summaryEn: "Else human bench calculates session counts and durations locally. Its semantic assessment asks for consent before sending reviewed excerpts to your signed-in AI host."
summaryZh: "else human bench 可在本机统计会话次数和时长。做语义评测时，复检后的对话片段需经授权才交给已登录的 AI 宿主处理。"
tags: ["agent-logs", "privacy", "macos"]
titleEn: "What else human bench can tell you about your agent sessions offline"
titleZh: "用本机日志复盘 Agent 会话，else human bench 能离线算出什么？"
type: "open-source"
version: "Project documentation verified 2026-12-10"
verified: "2026-12-11"
status: "current"
tested: false
project: "7c6e5d90df676efb85e6fe21b31a8e0ccfe911bfd696050ffdfe5ac13de8ce79"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-11T04:00:02+08:00"
sources: [{"title": "elsewhere-news/else-human-bench", "url": "https://github.com/elsewhere-news/else-human-bench"}]
---
<p lang="zh-CN">想知道自己开过多少次 Agent 会话、用了多久，可以先看 else human bench 的离线统计。项目文档说，工具以只读方式读取本机原始日志，在本机解析和去重，再从日志事件计算次数、用量、时长及分布。</p>

<p lang="en">If you want to know how many agent sessions you’ve had or how long they lasted, else human bench starts with offline metrics. Its docs say it reads raw logs without modifying them, then parses and deduplicates events locally to calculate counts, usage, durations, and distributions.</p>

<p lang="zh-CN">要做语义评测，则需同意让当前登录的 AI 宿主处理复检后的对话片段。项目方称，写入快照前会遮蔽可识别的凭据。是否向 Elsewhere 回传匿名汇总统计，可以另作选择。</p>

<p lang="en">Semantic assessment requires consent for the AI host you’re signed into to process reviewed conversation excerpts. The project says it masks identifiable credentials before writing snapshots. Sharing anonymized aggregate statistics with Elsewhere is a separate choice.</p>

<p lang="zh-CN">项目列出的入口包括 Claude Code、Codex、Cursor 和 Antigravity，并报告已在 macOS 完成端到端验证。本文依据项目文档，未运行工具。<a href="https://github.com/elsewhere-news/else-human-bench">项目说明</a></p>

<p lang="en">The project lists Claude Code, Codex, Cursor, and Antigravity as entry points and reports end-to-end testing on macOS. This write-up draws on the documentation, with no hands-on run. <a href="https://github.com/elsewhere-news/else-human-bench">Project documentation</a></p>
