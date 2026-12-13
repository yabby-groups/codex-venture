---
category: "agents"
summaryEn: "Pi Bot v0.2.2 checks web pages and RSS feeds before calling the model. Quiet checks use zero model tokens, and detected changes trigger a phone notification."
summaryZh: "Pi Bot v0.2.2 先检查网页或 RSS。没有变化就不消耗模型 Token，发现变化才启动 Bot 并推送到手机。"
tags: ["pi-bot", "rss"]
titleEn: "Pi Bot’s scheduled checks wake the agent only when something changes"
titleZh: "Pi Bot 定时检查发现变化后才唤醒 Agent"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-13T12:00:22+08:00"
sources: [{"title": "Pi Bot v0.2.2", "url": "https://github.com/w01fb0ss/PiBot/releases/tag/v0.2.2"}]
---
<p lang="zh-CN">Pi Bot 在 12 月 13 日发布的 v0.2.2 中，让普通程序先跑定时检查。网页、RSS、链接状态和命令都可以作为检查来源。据发布说明，结果没变时，检查不会进入对话，也不消耗模型 Token。检测到变化时，Pi Bot 才唤醒 Bot，并向手机推送通知。<a href="https://github.com/w01fb0ss/PiBot/releases/tag/v0.2.2">发布说明</a></p>

<p lang="en">In v0.2.2, released December 13, Pi Bot runs scheduled checks in code before calling a model. It can check web pages, RSS feeds, link status, or command results. According to the release notes, an unchanged result stays out of the conversation and uses no model tokens. A change wakes the bot and triggers a phone notification. <a href="https://github.com/w01fb0ss/PiBot/releases/tag/v0.2.2">Release notes</a></p>

<p lang="zh-CN">比如，跟踪一个开源项目时，可以先检查发布订阅里有没有新条目，再让模型概括新版改了什么、哪些变化值得跟进。这种拆法适合有明确信号的任务，例如新增 RSS 条目。反复检查失败时，Pi Bot 会给出原因，例如网站返回 404，方便区分订阅地址失效和确实没有更新。</p>

<p lang="en">To follow an open-source project, for example, you could check its release feed for a new entry, then ask the model to summarize what changed and what deserves a closer look. This works well when there’s a clear signal, such as a new RSS entry. Pi Bot reports a reason when checks fail repeatedly, such as a site returning a 404, so you can tell a broken feed URL from a quiet feed.</p>
