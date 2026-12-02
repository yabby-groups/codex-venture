---
category: "audio"
summaryEn: "Follow the app’s documented data path from system audio capture through transcription, model generation, and optional cloud note sync."
summaryZh: "顺着项目文档核对四个环节，确认采集的是哪一路声音，转写、模型请求和笔记分别去了哪里。"
tags: ["realtime-interview-copilot", "electron", "byok", "speech-to-text"]
titleEn: "Where does your audio go in Realtime Interview Copilot?"
titleZh: "自带 API 密钥时，Realtime Interview Copilot 把音频发到哪儿？"
type: "workflows"
version: "macOS and Windows desktop architecture described by Ved Gupta on 2026-12-01"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-03T04:01:20+08:00"
sources: [{"title": "How I built an open-source, BYOK desktop interview copilot with Electron, Next.js 16, and Cloudflare Workers", "url": "https://dev.to/innovatorved/how-i-built-an-open-source-byok-desktop-interview-copilot-with-electron-nextjs-16-and-22gl"}]
---
<p lang="zh-CN">Realtime Interview Copilot 在 macOS 和 Windows 上直接采集系统声音。开发者 Ved Gupta 介绍，应用用 Electron 的音频回环功能从电脑正在播放的声音取音，另提供按键开启麦克风的模式。经与会者同意后使用时，先确认采集的是哪一路，再看转写服务设在何处。<a href="https://dev.to/innovatorved/how-i-built-an-open-source-byok-desktop-interview-copilot-with-electron-nextjs-16-and-22gl">Gupta 的项目说明</a></p>

<p lang="en">Realtime Interview Copilot captures system audio directly on macOS and Windows. Developer Ved Gupta describes how the app uses Electron’s audio loopback to capture what the computer plays and offers a separate push-to-talk microphone mode. Once participants agree to transcription, check which input you’re capturing and where the transcription service runs. <a href="https://dev.to/innovatorved/how-i-built-an-open-source-byok-desktop-interview-copilot-with-electron-nextjs-16-and-22gl">Gupta’s project write-up</a></p>

<p lang="zh-CN">选用 Deepgram 转写时，桌面客户端会把语音转写请求直接发给 Deepgram。生成回答则看另一项设置。选择 OpenAI 等托管模型时，生成请求直接发给所选服务商。选择本机的 Ollama 或 LM Studio 时，生成请求发往本机端点。即便生成设在本机，选用 Deepgram 的转写仍会走云端。</p>

<p lang="en">If Deepgram handles transcription, the desktop client sends speech-to-text requests directly to Deepgram. Answer generation follows a separate setting. Choose a hosted model such as OpenAI and the generation request goes straight to that provider. Choose Ollama or LM Studio on your machine and it goes to that local endpoint. Deepgram transcription still runs in the cloud when generation runs locally.</p>

<p lang="zh-CN">自带 API 密钥决定用谁的账户发请求。Gupta 说，应用用 Electron 的 <code>safeStorage</code> 把密钥加密后存到本机。旧 Cloudflare Worker 的生成和转写代理已停用，Worker 仍处理登录，也支持可选的云笔记同步。会前可拿一段非敏感音频，按采集、转写、生成、笔记四项对照当前设置，尤其确认笔记同步是否开启。这份核对依据作者公开的架构说明，未实测网络流量。</p>

<p lang="en">Bringing your own API key determines whose account the request uses. Gupta says the app encrypts keys on disk with Electron’s <code>safeStorage</code>. The old Cloudflare Worker endpoints for generation and transcription have been retired. The Worker still handles sign-in and supports optional cloud note sync. Before a meeting, use a non-sensitive audio clip to check your capture, transcription, generation, and note settings, especially whether note sync is on. This checklist follows the developer’s architecture description without an independent traffic test.</p>
