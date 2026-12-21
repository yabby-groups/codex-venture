---
category: "coding"
summaryEn: "Nery’s documentation describes a local Windows search tool for screen and audio history, with one privacy distinction: masking text does not edit screenshots."
summaryZh: "Nery 的文档介绍了一款在 Windows 本地搜索屏幕和音频记录的工具；文字脱敏不会修改截图，是使用前值得注意的区别。"
tags: ["windows", "local-ai", "privacy"]
titleEn: "Nery makes Windows screen and audio history searchable, but leaves screenshots intact"
titleZh: "Nery 搜索 Windows 屏幕和音频记录，但截图不会脱敏"
type: "insights"
version: "Nery 0.2.0；2026-12-21 项目文档"
verified: "2026-12-22"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-22T00:08:56+08:00"
sources: [{"title": "Nery – a local, offline Windows Recall alternative (OCR and audio and localLLM", "url": "https://github.com/juralle/nery"}]
---
<p lang="zh-CN">Nery 想让 Windows 用户找回看过或听过的内容：项目 README 称，它在后台采集屏幕、系统音频和麦克风，再通过文字识别与转写供用户搜索。一个容易影响使用决定的细节是，敏感文字在存储前会被遮蔽，但截图本身不会被编辑，因此截图里仍可能保留这些内容。</p>

<p lang="en">Nery aims to help Windows users find things they have seen or heard. Its README says it captures the screen, system audio and microphone in the background, then makes the material searchable through text recognition and transcription. One detail matters when deciding whether to use it: sensitive text is masked before storage, but screenshots themselves are not edited and may still contain that information.</p>

<p lang="zh-CN">按照 <a href="https://github.com/juralle/nery">项目文档</a>，Nery 支持 64 位 Windows 10 和 11，首次运行需下载数 GB 模型，此后采集、识别和 AI 处理均在本机离线进行。文档列出至少 8GB 内存、约 5–8GB 的应用与模型空间；截图和音频还会随保留设置占用额外空间。这些是项目方的说明，尚无独立运行记录验证。</p>

<p lang="en">According to the <a href="https://github.com/juralle/nery">project documentation</a>, Nery supports 64-bit Windows 10 and 11. It downloads several gigabytes of models on first launch, after which capture, recognition and AI processing run locally offline. The documentation lists at least 8 GB of RAM and approximately 5–8 GB for the application and models; screenshots and audio require additional space depending on retention settings. These are project claims, without an independent run in the available record.</p>

<p lang="zh-CN">Nery 是商业软件：仓库公开了界面源码供查看，但采集、识别和 AI 后端是专有组件，并未包含在仓库中。选择它时，本地处理的承诺与截图保存方式、磁盘占用和后端不可审查的限制需要一起考虑。</p>

<p lang="en">Nery is commercial software. The repository makes its interface source available for review, but the capture, recognition and AI backend is proprietary and is not included. Its local-processing claim should be weighed alongside screenshot storage, disk use and the inability to inspect the backend.</p>
