---
category: "open-source"
summaryEn: "Pulse describes a 3D engine whose commands run without a display and can return JSON, giving coding agents a program-readable interface."
summaryZh: "Pulse 为 3D 游戏引擎提供无界面命令和 JSON 输出，让编程代理有机会通过程序读取操作结果。"
tags: ["pulse", "game-engines", "coding-agents"]
titleEn: "Pulse gives coding agents a headless, JSON-speaking 3D engine"
titleZh: "Pulse 让编程代理通过无界面命令操作 3D 引擎"
editorial: {"score": 63, "tier": "standard", "audience": "core"}
published: "2026-12-27T08:23:36+08:00"
sources: [{"title": "michidk/pulse", "url": "https://github.com/michidk/pulse"}]
---
<p lang="zh-CN">让编程代理检查 3D 游戏时，Pulse 的思路是把操作放进命令行。项目介绍称，每条命令都能在没有显示器的情况下运行，使用 <code>--json</code> 输出一个 JSON 对象，并以退出码表示结果。结构化输出和退出码为程序读取结果提供了入口。</p>

<p lang="en">Pulse puts game operations on the command line so coding agents can inspect a 3D game. The project says every command can run without a display, print one JSON object with <code>--json</code>, and report its result through an exit code. Structured output and exit codes give programs a way to read those results.</p>

<p lang="zh-CN">这个于 2026 年 12 月 23 日创建的 <a href="https://github.com/michidk/pulse">MIT 项目</a>使用 Blood 编写，作者称它支持 Windows、macOS、Linux 和网页，并提供浏览器演示。现有资料没有展开具体检查和操控命令；本文依据项目介绍，未实际运行，也不能据此判断代理能完成哪些测试。</p>

<p lang="en">The <a href="https://github.com/michidk/pulse">MIT-licensed project</a>, created on December 23, 2026, is written in Blood. Its author says it supports Windows, macOS, Linux and the web, and provides a browser demo. The available material does not spell out the individual inspection and control commands. This article is based on the project description; we have not run it and cannot establish which tests an agent can complete.</p>
