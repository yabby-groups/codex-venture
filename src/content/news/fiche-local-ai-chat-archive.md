---
category: "coding"
summaryEn: "fiche brings exports from multiple AI services into a self-hosted search archive, but Gemini prompts cannot be grouped back into their original conversations."
summaryZh: "fiche 将多个 AI 服务的导出记录收进自托管搜索归档，但 Gemini 提示词无法还原到原来的对话中。"
tags: ["fiche", "self-hosted", "ai-chat", "search"]
titleEn: "fiche searches AI chat exports on your own machine, with a Gemini caveat"
titleZh: "fiche 把 AI 聊天记录收进本机搜索，但 Gemini 对话无法还原"
type: "insights"
version: "README verified 2026-12-30"
verified: "2026-12-30"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-30T12:05:43+08:00"
sources: [{"title": "Show HN: Self-hosted archive for all your AI chats, instantly searchable", "url": "https://github.com/ameesme/fiche"}]
---
<p lang="zh-CN">换用 AI 服务时，旧对话往往散落在不同的导出文件里。fiche 项目试图把这些记录收进自己机器上的一个可搜索归档：其 README 称，它可以读取 Claude、ChatGPT、Grok、DeepSeek、Gemini 以及 Claude Code、Codex 和 pi 的完整导出。</p>

<p lang="en">When you switch AI services, old conversations can end up scattered across export files. The fiche project aims to bring them into one searchable archive on your own machine. Its README says it reads full exports from Claude, ChatGPT, Grok, DeepSeek and Gemini, as well as Claude Code, Codex and pi.</p>

<p lang="zh-CN">Gemini 用户需要留意一个取舍：项目说明称，Gemini 导出的提示词没有标明所属对话，因此 fiche 会把每条提示词单独作为一条记录，而无法按原对话还原。Mistral 暂不受支持，原因是项目尚未找到可靠的导出格式说明。项目采用 MIT 许可证；以上能力来自项目文档，未经本站运行验证。<a href="https://github.com/ameesme/fiche">查看 fiche 项目</a>。</p>

<p lang="en">There is a tradeoff for Gemini users: according to the project, its exports do not identify which conversation a prompt came from, so fiche stores each prompt as a separate entry instead of reconstructing the original chat. Mistral is not supported because the project lacks a reliable description of its export format. The project is MIT-licensed; these capabilities come from its documentation and have not been tested by our editors. <a href="https://github.com/ameesme/fiche">Visit the fiche project</a>.</p>
