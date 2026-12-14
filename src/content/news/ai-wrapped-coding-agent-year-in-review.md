---
category: "open-source"
summaryEn: "An MIT-licensed project turns local coding-agent logs into an animated year-in-review page, with limits on which usage habits it can count."
summaryZh: "一个 MIT 许可项目将本地编程助手日志变成动画年度回顾页面，但部分使用习惯只能统计记录完整 token 用量的工具。"
tags: ["ai-wrapped", "codex", "claude-code"]
titleEn: "Turn coding-agent logs into a year-in-review page with ai-wrapped"
titleZh: "用 ai-wrapped 把编程助手日志做成年终回顾"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-14T22:00:19+08:00"
sources: [{"title": "iam26phi/ai-wrapped", "url": "https://github.com/iam26phi/ai-wrapped"}]
---
<p lang="zh-CN">想看看自己一年里什么时候最爱找 AI 写代码？ai-wrapped 项目称，它能读取本机编程助手的会话日志，生成一张独立的动画 HTML 页面，展示消息数量、活跃时间、最常使用的助手和常用语等信息。</p>

<p lang="en">Want to see when you turned to AI coding assistants most often over the year? The ai-wrapped project says it reads locally stored conversation logs and produces a self-contained animated HTML page showing message counts, active times, most-used assistants, catchphrases, and more.</p>

<p lang="zh-CN">README 列出的来源包括 Claude Code 的 <code>~/.claude/projects</code> 和 <code>~/.claude/history.jsonl</code>，以及 Codex 的 <code>~/.codex/sessions</code>。Codex 的压缩日志需要 <code>zstd</code>。部分使用习惯按 API 请求统计，只有每次请求都记录 token 用量的工具才会出现在对应卡片中。项目采用 MIT 许可；这些功能描述来自项目文档，本站未运行验证。生成的页面可能包含个人会话信息，分享前应先检查内容。<a href="https://github.com/iam26phi/ai-wrapped">项目主页</a>还提供使用虚构数据的演示。</p>

<p lang="en">The README lists Claude Code’s <code>~/.claude/projects</code> and <code>~/.claude/history.jsonl</code>, plus Codex’s <code>~/.codex/sessions</code>, among its sources. Compressed Codex logs require <code>zstd</code>. Some usage habits are calculated per API request, and the corresponding card includes only tools that log token usage for every request. The project is MIT licensed; these feature descriptions come from its documentation and have not been tested by our editors. A generated page may contain personal conversation information, so check it before sharing. The <a href="https://github.com/iam26phi/ai-wrapped">project page</a> also links to a demo using fictitious data.</p>
