---
category: "coding"
summaryEn: "Search installed ChatGPT plugins with /plugins, then autocomplete a mention in your prompt. Version 0.177.0 also preserves mentions when you edit and resend an earlier prompt."
summaryZh: "用 /plugins 查找已安装的 ChatGPT 插件，再用自动补全把它写进提示词。0.177.0 也修复了编辑并重发旧提示词时插件引用丢失的问题。"
tags: ["codex", "codex-cloud", "chatgpt-plugins"]
titleEn: "Codex Cloud adds search and autocomplete for installed ChatGPT plugins"
titleZh: "Codex Cloud 支持搜索已安装的 ChatGPT 插件并自动补全引用"
editorial: {"score": 55, "tier": "standard", "audience": "core"}
published: "2026-12-11T10:00:13+08:00"
sources: [{"title": "0.177.0", "url": "https://github.com/openai/codex/releases/tag/rust-v0.177.0"}]
---
<p lang="zh-CN">在 Codex Cloud 写提示词时，如果忘了某个已安装的 ChatGPT 插件叫什么，可以用 <code>/plugins</code> 搜索，再通过自动补全把它加入提示词。这两项变化见于 OpenAI 的 0.177.0 发布说明。</p>

<p lang="en">If you forget the name of an installed ChatGPT plugin while writing a prompt in Codex Cloud, use <code>/plugins</code> to find it, then autocomplete its mention in the prompt. OpenAI lists both changes in the 0.177.0 release notes.</p>

<p lang="zh-CN">同一版本也修复了插件引用在复用提示词时丢失的问题。调出旧提示词、修改后再发送时，原有的插件引用会保留。</p>

<p lang="en">The same release fixes plugin mentions getting dropped when you reuse a prompt. If you recall an earlier prompt, edit it, and send it again, its plugin mentions are preserved.</p>
