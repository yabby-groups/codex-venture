---
category: "coding"
summaryEn: "The now-unmaintained NotesOllama gives Mac developers a design to study. It uses the Accessibility API to reach Apple Notes and a separate connection to run inference through Ollama."
summaryZh: "已停止维护的 NotesOllama 留下了一个可借鉴的设计：用 macOS 辅助功能访问 Apple Notes，通过单独的连接交给 Ollama 推理。"
tags: ["macos", "accessibility", "ollama"]
titleEn: "How NotesOllama connected Apple Notes to a local model"
titleZh: "NotesOllama 怎样借辅助功能把本地模型接进 Apple Notes"
type: "insights"
version: "Project documentation as of 2026-11-29, no longer maintained"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-11-30T04:02:18+08:00"
sources: [{"title": "Show HN: NotesOllama – I added local LLM support to Apple Notes (through Ollama)", "url": "https://smallest.app/notesollama"}]
---
<p lang="zh-CN">NotesOllama 把 Apple Notes 和 Ollama 接起来的办法，是让一个独立的 Mac 应用通过 macOS 辅助功能 API 访问备忘录。项目文档列出的分工很具体：AXSwift 负责访问 Notes，OllamaKit 负责连接 Ollama，默认使用本机的 11434 端口。</p>

<p lang="en">NotesOllama connects Apple Notes to Ollama through a separate Mac app that accesses Notes using the macOS Accessibility API. The project documentation names the pieces: AXSwift handles access to Notes, while OllamaKit connects to Ollama on local port 11434 by default.</p>

<p lang="zh-CN">提示词是另一处可借鉴的设计。文档把默认提示词放在应用包内的 <code>commands.json</code>，修改后可从魔杖菜单重启加载。要给另一个 Mac 应用加类似功能，可以先确认辅助功能接口能提供所需文本，再把提示词配置和模型连接分开处理。项目已停止维护，本文依据项目文档梳理设计，未运行应用。<a href="https://smallest.app/notesollama">NotesOllama 项目入口</a></p>

<p lang="en">The prompts are another design detail worth borrowing. The docs place the defaults in <code>commands.json</code> inside the app bundle and describe reloading them by restarting from the magic wand menu. If you’re building something similar for another Mac app, first check that its accessibility interface exposes the text you need. Then treat prompt configuration and the model connection as separate pieces. The project is no longer maintained. This article draws on its documentation, and we did not run the app. <a href="https://smallest.app/notesollama">NotesOllama project page</a></p>
