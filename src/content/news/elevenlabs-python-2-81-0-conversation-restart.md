---
category: "audio"
summaryEn: "Voice apps have two upgrade checks: start a fresh conversation after ending one, and verify that audio restart picks up input from the replacement microphone stream."
summaryZh: "语音应用升级时有两个回归点。结束后再聊要创建新会话对象，音频重启后要确认替换的麦克风流能收到输入。"
tags: ["elevenlabs", "python-sdk", "voice-assistants"]
titleEn: "ElevenLabs Python SDK 2.81.0 makes conversation objects single-use"
titleZh: "ElevenLabs Python SDK 2.81.0 将会话对象改为单次使用"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-02T10:00:32+08:00"
sources: [{"title": "v2.81.0", "url": "https://github.com/elevenlabs/elevenlabs-python/releases/tag/v2.81.0"}]
---
<p lang="zh-CN">ElevenLabs 12 月 1 日发布的 Python SDK v2.81.0 把会话对象改为单次使用，并在重启音频时替换麦克风流。这两项变化均来自贡献者 <code>electather</code>。如果语音助手的「再聊一次」和「恢复麦克风」共用一段重启逻辑，升级时值得检查它如何处理会话对象和音频输入。</p>

<p lang="en">ElevenLabs’ Python SDK v2.81.0, released December 1, makes conversation objects single-use and replaces the microphone stream when audio restarts. Contributor <code>electather</code> made both changes. If your voice assistant routes “Talk again” and “Restore microphone” through the same restart logic, check how that code handles the conversation object and audio input.</p>

<p lang="zh-CN">升级时可以安排两个回归用例。先结束一段会话，再点「再聊一次」，确认应用创建了新的会话对象，并能开始下一段对话。再走一遍音频重启流程，确认替换后的麦克风流能收到新输入。<a href="https://github.com/elevenlabs/elevenlabs-python/releases/tag/v2.81.0">官方发布说明</a></p>

<p lang="en">Run two regression checks when upgrading. End a conversation and select “Talk again,” then verify that the app creates a fresh conversation object and starts the next exchange. Then exercise the audio restart path and verify that the replacement microphone stream receives new input. <a href="https://github.com/elevenlabs/elevenlabs-python/releases/tag/v2.81.0">Official release notes</a></p>
