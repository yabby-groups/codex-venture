---
category: "coding"
summaryEn: "Compunity logs full requests for 30 days by default. When you connect an email assistant or finish debugging one, check what gets logged next and what is already stored."
summaryZh: "Compunity 默认完整记录请求 30 天。接入邮件助手或结束排障时，要分别检查后续请求怎么记，以及已有日志里还存着什么。"
tags: ["compunity", "local-llm", "logging"]
titleEn: "Compunity keeps old prompts when you turn off content logging"
titleZh: "Compunity 停记请求内容后，旧提示词还在"
type: "insights"
version: "1.0.0 (Windows and Linux)"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T20:02:09+08:00"
sources: [{"title": "Show HN: Compunity – Local LLM with Monitoring", "url": "https://compunity.ai/"}]
---
<p lang="zh-CN">把邮件助手或合同摘要工具接到 Compunity 前，可以先决定要不要存下请求原文。Compunity 官网介绍的 Windows 和 Linux 版 1.0.0 默认完整记录 30 天，日志可包含提示词和模型回答。切到「不记录内容」后，后续请求仍有日志条目，但条目省去内容。切到「关闭」后，后续请求停止写入日志。两种切换都会保留旧条目已有的内容。<a href="https://compunity.ai/">Compunity 官网</a></p>

<p lang="en">Before connecting an email assistant or a contract summarizer to Compunity, decide whether you need to save the original request text. The project site says version 1.0.0 for Windows and Linux defaults to full logging for 30 days, which can include prompts and model responses. Switching to content-free logging keeps entries for new requests but omits their contents. Turning logging off stops new requests from being logged. Either change leaves the contents of existing entries intact. <a href="https://compunity.ai/">Compunity project site</a></p>

<p lang="zh-CN">日志级别和保留期都可以按应用设置。接入处理真实邮件的助手前，先选好它的日志级别。如果为了排障临时开启完整记录，收尾时再单独查看已有条目和保留期，确认哪些原文仍留在日志里。本文依据官网说明，未运行软件验证保留期调整对旧条目何时到期的影响。</p>

<p lang="en">You can set the logging level and retention period separately for each app. Choose a logging level for your assistant before connecting it to real email. If you enable full logging temporarily to troubleshoot, review the existing entries and the retention setting afterward to see what text is still in the log. This article draws on the project documentation. We did not run the software to verify how a retention change affects when existing entries expire.</p>
