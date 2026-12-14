---
category: "agents"
summaryEn: "An experimental bridge describes a local Whisper-to-Premiere workflow for agents, with clear gaps in the editing operations available through UXP."
summaryZh: "一个实验性桥接工具提供本地 Whisper 转录与 Premiere 句子级剪辑思路，但 UXP 接口仍限制了部分操作。"
tags: ["premiere-pro", "ai-agent", "whisper"]
titleEn: "Video Agent Bridge brings transcript-based agent editing to Premiere"
titleZh: "让 Agent 按文字稿剪 Premiere，先看这个桥接工具的操作边界"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-14T14:00:20+08:00"
sources: [{"title": "ZeusSheen/video-agent-bridge", "url": "https://github.com/ZeusSheen/video-agent-bridge"}]
---
<p lang="zh-CN"><a href="https://github.com/ZeusSheen/video-agent-bridge">Video Agent Bridge</a> 想让剪辑师把文字稿交给 AI Agent，辅助剪辑 Premiere 时间线。项目 README 描述了使用本地 Whisper 转录并按句子剪切的流程；桥接工具通过 Adobe 的 UXP API 操作 Premiere，也面向 After Effects。</p>

<p lang="en"><a href="https://github.com/ZeusSheen/video-agent-bridge">Video Agent Bridge</a> aims to let editors give an AI agent a transcript to help edit a Premiere timeline. Its README describes a sentence-level cutting workflow using local Whisper transcription. The bridge uses Adobe’s UXP APIs to operate Premiere and also targets After Effects.</p>

<p lang="zh-CN">项目标为实验性的 v0.9.0，要求 Windows 和 Premiere Pro 26.3 或更新版本，作者报告的测试环境是 Windows 11 与 Premiere Pro 27.1。README 也列出操作边界：Premiere 的 UXP API 无法通过该工具新建轨道、关联或取消关联片段、创建字幕或添加音频转场。以上能力和测试环境来自项目文档，本站未运行验证。</p>

<p lang="en">The project is marked experimental at v0.9.0. It requires Windows and Premiere Pro 26.3 or later; the authors report testing on Windows 11 with Premiere Pro 27.1. The README also lists limits of Premiere’s UXP API: the bridge cannot add tracks, link or unlink clips, create captions, or add audio transitions. These capabilities and test conditions come from the project documentation; this publication has not run it.</p>
