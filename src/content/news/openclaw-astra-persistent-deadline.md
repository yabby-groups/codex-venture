---
category: "agents"
summaryEn: "OpenClaw adds a Persistent mode for Astra through its bundled Codex runtime and the direct OpenAI Responses API. The same deadline carries through context compaction and replay."
summaryZh: "OpenClaw 为 Astra 新增长时推理模式，支持内置 Codex 运行时和直连 OpenAI Responses API。上下文压缩和重放也沿用同一个截止时间。"
tags: ["openclaw", "gpt-6-3-astra", "reasoning"]
titleEn: "Astra shares one 24-hour deadline across tool calls in OpenClaw"
titleZh: "OpenClaw 里的 Astra 跨工具调用共用一个 24 小时截止时间"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-12T14:00:15+08:00"
sources: [{"title": "openclaw 2026.12.10", "url": "https://github.com/openclaw/openclaw/releases/tag/v2026.12.10"}]
---
<p lang="zh-CN">OpenClaw 在 12 月 12 日发布的 2026.12.10 版中，为 GPT‑6.3 Astra 加入 Persistent 推理模式。发布说明写道，使用 <code>/think persistent</code> 后，后续的工具调用、为腾出上下文空间而进行的压缩，以及重放都会沿用最初的 24 小时截止时间。举例来说，假设任务已运行 6 小时，此时发起下一次工具调用，离原定截止时间只剩 18 小时。</p>

<p lang="en">OpenClaw added a Persistent reasoning mode for GPT‑6.3 Astra in version 2026.12.10, released December 12. According to the release notes, <code>/think persistent</code> carries the original 24-hour deadline across tool calls, context compaction, and replay. For example, if the task makes its next tool call six hours in, only 18 hours remain before the original deadline.</p>

<p lang="zh-CN">发布说明列出了两种支持的接入方式。通过 ChatGPT 订阅使用 Astra 的用户可以走 OpenClaw 内置的 Codex 运行时，直连 OpenAI Responses API 的用户也可以启用这个模式。发布说明将这项改动归功于 @VACInc、@RomneyDa 和 @vyctorbrzezowski。</p>

<p lang="en">The release notes list two supported routes. Astra users connecting through a ChatGPT subscription can use OpenClaw’s bundled Codex runtime, and users connecting directly to the OpenAI Responses API can enable the mode as well. OpenClaw credits @VACInc, @RomneyDa, and @vyctorbrzezowski for the change.</p>
