---
category: "coding"
summaryEn: "OpenCode v2.4.6 can read supported screen recordings on Gemini’s native API routes. In long sessions, it can trim older clips to recover from an oversized request."
summaryZh: "OpenCode v2.4.6 在 Gemini 原生接口上支持直接读取录屏。长会话遇到请求超限时，较早附上的片段可能被裁减。"
tags: ["opencode", "gemini", "debugging"]
titleEn: "OpenCode can read bug recordings through Gemini’s native APIs"
titleZh: "OpenCode 能直接读复现录屏了，先确认走的是 Gemini 原生接口"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-09T16:00:40+08:00"
sources: [{"title": "v2.4.6", "url": "https://github.com/anomalyco/opencode/releases/tag/v2.4.6"}]
---
<p lang="zh-CN">排查界面问题时，可以把复现录屏交给 OpenCode 的 <code>read</code> 工具。12 月 8 日发布的 v2.4.6 支持直接读取受支持的音频和视频文件。交文件前先核对请求走的接口。这项能力适用于 Gemini 原生的 <code>generate-content</code> 和 <code>interactions</code> 路径。</p>

<p lang="en">If you have a screen recording of a UI bug, OpenCode’s <code>read</code> tool can now open it directly. Version 2.4.6, released December 8, adds support for compatible audio and video files. Check the API route before handing over the file. The feature works on Gemini’s native <code>generate-content</code> and <code>interactions</code> routes.</p>

<p lang="zh-CN">会话对保留的媒体数量和体积设有滚动上限。如果供应商因附件过多或请求体过大而拒绝请求，OpenCode 会先裁减较早的内嵌媒体，再视需要压缩会话上下文。长时间排查时，可以把复现问题的关键几秒单独留成文件，后续需要时再附上。</p>

<p lang="en">Sessions cap how many clips they retain and how much space those clips take up. If the provider rejects a request because it has too many attachments or the body is too large, OpenCode trims older inline media before resorting to context compaction. For a long debugging session, keep the few seconds that show the bug in a separate file so you can attach them again if needed.</p>
