---
category: "coding"
summaryEn: "Almma’s browser extension adds a review step when you paste into supported AI chats. You choose which flagged details to replace and can look up the originals in a private panel."
summaryZh: "Almma 的浏览器扩展让你在支持的 AI 网页上先审阅粘贴内容，再逐项决定换掉哪些个人信息。回复沿用占位符时，还能在私有面板里查原值。"
tags: ["privacy", "browser-extensions", "pii"]
titleEn: "Choose which names to hide before pasting an email into AI chat"
titleZh: "把客户邮件粘进 AI 聊天框前，先选哪些姓名要替换"
type: "insights"
version: "Chrome and Firefox project documentation reviewed 2026-12-04"
verified: "2026-12-07"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-07T12:04:48+08:00"
sources: [{"title": "Show HN: PII Guard – local Chrome extension that redacts PII before AI chats", "url": "https://github.com/almma-ai/pii-guard"}]
---
<p lang="zh-CN">想让网页 AI 润色客服邮件时，可以先把收件人姓名换成 [NAME_1]。Almma 的 PII Guard README 描述了一次粘贴预审：扩展先拦下文本，在面板里列出标记到的姓名、邮箱等信息和对应的占位符，由你逐项选择替换。如果 AI 的回复里带回了占位符，扩展还能在私有面板里显示原值。</p>

<p lang="en">Before asking a web chatbot to polish a customer email, you can swap the recipient’s name for [NAME_1]. Almma’s PII Guard README describes a review step on paste. The extension holds the text back, lists flagged details such as names and email addresses alongside their placeholders, and lets you choose which ones to replace. If the AI returns a placeholder in its reply, the extension can show the original value in a private panel.</p>

<p lang="zh-CN">Almma 称，这款 Chrome 和 Firefox 扩展在浏览器本地处理文本。README 列出的范围是 Claude、ChatGPT、Gemini、面向工作或学校账号的 Microsoft Copilot Chat，以及 Almma 自己的聊天网页。可以用一封含虚构姓名和邮箱的邮件走一遍预审，看看哪些内容会被标记，再检查输入框里还留下了什么。本文依据项目文档，未运行扩展。识别范围和合规要求仍需按实际场景判断。<a href="https://github.com/almma-ai/pii-guard">PII Guard 官方仓库</a></p>

<p lang="en">Almma says the Chrome and Firefox extension processes text locally in the browser. The README lists the web versions of Claude, ChatGPT, Gemini, Microsoft Copilot Chat for work and school accounts, and Almma’s own chat. Try the review with an email containing a fictional name and address, then check both what gets flagged and what remains in the message box. This write-up is based on the documentation. We did not run the extension. Assess detection coverage and compliance requirements for your own use case. <a href="https://github.com/almma-ai/pii-guard">Official PII Guard repository</a></p>
