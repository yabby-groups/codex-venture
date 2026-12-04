---
category: "coding"
summaryEn: "Readback speaks short progress updates and lets you answer some permission prompts by voice. Unclear replies and protected commands return to the keyboard."
summaryZh: "Readback 会念出简短进度，也支持用语音回应部分权限请求。遇到含糊答复或受保护的命令，仍需回到键盘处理。"
tags: ["claude-code", "voice", "accessibility"]
titleEn: "Three ways to answer Claude Code permission prompts by voice, and when you’ll need the keyboard"
titleZh: "Readback 回应 Claude Code 权限请求的三种说法，什么时候得回到键盘？"
type: "insights"
version: "Claude Code 2.1.275+"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-05T04:02:02+08:00"
sources: [{"title": "Show HN: Readback – hear Claude Code and approve its prompts by voice", "url": "https://github.com/badedokun/readback"}]
---
<p lang="zh-CN">Readback 的 README 列出三种用语音回应权限请求的答法。说「go ahead」同意，说「no」拒绝，说「show me」则回到屏幕上处理。如果插件无法判断你说了什么，或请求涉及受保护的命令，就会回到 Claude Code 的普通键盘确认框。手上忙着时，Readback 也能在一轮结束后念一两句摘要，并在会话空闲或需要权限时提醒你。<a href="https://github.com/badedokun/readback">Readback 项目与演示</a></p>

<p lang="en">Readback’s README documents three ways to answer a permission prompt by voice. Say “go ahead” to approve, “no” to deny, or “show me” to handle it on screen. If your reply is unclear or the request involves a protected command, Readback returns control to Claude Code’s standard keyboard dialog. When your hands are busy, it can also read out a sentence or two at the end of a turn and alert you when the session is idle or needs permission. <a href="https://github.com/badedokun/readback">Readback project and demo</a></p>

<p lang="zh-CN">只想听提醒可以选 <code>alerts</code>，希望听简短进度可以选 <code>brief</code>。README 要求 Claude Code 2.1.275 或以上，插件在 Claude Code 内安装。语音输入用内置的 <code>/voice</code> 听写，播报用 macOS 的 <code>say</code> 或 Linux 的 Piper、espeak-ng。项目演示用了真实会话，送进麦克风的是合成语音。本文依据项目文档，未测试实际收音或识别效果。</p>

<p lang="en">Choose <code>alerts</code> if you only want notifications, or <code>brief</code> if you also want short progress updates. The README calls for Claude Code 2.1.275 or later, with the plugin installed inside Claude Code. Voice input uses built-in <code>/voice</code> dictation. Speech output uses <code>say</code> on macOS or Piper or espeak-ng on Linux. The project demo uses a real session with synthesized speech fed into the microphone. This write-up draws on the project documentation and does not include a microphone or recognition test.</p>
