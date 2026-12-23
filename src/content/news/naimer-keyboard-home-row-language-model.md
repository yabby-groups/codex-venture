---
category: "coding"
summaryEn: "Naimer Keyboard uses a local language model to turn ten home-row keys into English text. Its documented requirements make it an experiment for Apple Silicon Mac users."
summaryZh: "Naimer Keyboard 用本地语言模型将中间一排的十键输入还原成英文文字。项目文档列出了 Apple Silicon Mac 上尝试它所需的条件。"
tags: ["keyboard", "local-ai", "macos"]
titleEn: "Ten keys, full sentences: a local model guesses what you meant to type"
titleZh: "只按中间一排十个键，让本地模型猜出完整英文"
type: "insights"
version: "README verified 2026-12-23"
verified: "2026-12-23"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-23T08:10:35+08:00"
sources: [{"title": "Show HN: Vibe Typing – Type without moving your fingers", "url": "https://github.com/jackn11/naimer-keyboard"}]
---
<p lang="zh-CN">只按键盘中间一排的十个键，也能输入完整英文句子。Jack Naimer 的项目 Naimer Keyboard 让每个键代表所在的一整列，再由 Mac 上运行的语言模型根据上下文推断用户想输入的单词。项目 README 给出的例子中，输入「ghd ajkdk gflsh fls jjj;s lfdf ghd laah dlg」会被还原成「the quick brown fox jumps over the lazy dog」。</p>

<p lang="en">Ten keys on the keyboard’s home row can stand in for a complete English sentence. In Jack Naimer’s Naimer Keyboard, each key represents its entire column, and a language model running on the Mac uses context to infer the intended words. The project README gives one example: “ghd ajkdk gflsh fls jjj;s lfdf ghd laah dlg” becomes “the quick brown fox jumps over the lazy dog.”</p>

<p lang="zh-CN">这个设计保留了传统打字时每根手指负责的列，但把选字的任务交给模型。它目前面向英文输入，需要 Apple Silicon Mac、macOS 14 或更新版本、美国或 ABC 键盘布局，以及约 3 GB 可用空间。项目提供<a href="https://github.com/jackn11/naimer-keyboard">官方仓库和安装说明</a>；README 说安装包未经 Apple 公证，首次打开需要在系统设置中手动允许。本文依据项目文档介绍，未运行或验证输入效果。</p>

<p lang="en">The design keeps each finger responsible for its familiar column while leaving the model to resolve the intended text. It currently targets English and requires an Apple Silicon Mac, macOS 14 or later, a U.S. or ABC keyboard layout, and about 3 GB of free space. The <a href="https://github.com/jackn11/naimer-keyboard">official repository</a> has installation instructions; its README says the installer is not notarized by Apple and must be allowed manually in system settings on first launch. This account is based on the project documentation; we have not run it or verified its typing performance.</p>
