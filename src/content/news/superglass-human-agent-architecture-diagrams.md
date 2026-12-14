---
category: "coding"
summaryEn: "Superglass proposes a local architecture editor where people draw in a browser and agents edit the same diagram through programmatic interfaces."
summaryZh: "Superglass 提出让人通过浏览器绘制架构图、让 Agent 通过程序接口修改同一张图；项目仍处于早期阶段。"
tags: ["architecture", "diagrams", "coding-agents"]
titleEn: "Superglass lets people and agents edit the same architecture diagram"
titleZh: "Superglass 让人和 Agent 修改同一张架构图"
type: "insights"
version: "early software; tested on Linux with Node 26"
verified: "2026-12-14"
status: "current"
tested: false
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-14T16:07:20+08:00"
sources: [{"title": "Show HN: Superglass – 2D/3D Agent Friendly Diagramming for Software Factories", "url": "https://superglass.dev/"}]
---
<p lang="zh-CN">人可以在浏览器里画架构图，Agent 和脚本则可以通过命令行、MCP 或 HTTP 修改同一张图：这是 <a href="https://superglass.dev/">Superglass</a> 提出的协作方式。项目页面称，编辑器在本机运行，图形和连接线可以分层绘制，再切换到 3D 查看。</p>

<p lang="en">A person can draw an architecture diagram in a browser while agents and scripts edit the same diagram through a command line, MCP, or HTTP. That is the workflow proposed by <a href="https://superglass.dev/">Superglass</a>. Its project page says the editor runs locally and lets users draw shapes and connectors in layers, then switch to a 3D view.</p>

<p lang="zh-CN">项目还提供负载模拟，用于寻找潜在瓶颈。不过它仍处于早期阶段：运行需要支持 WebGL 的浏览器和 Node.js 22.12 或更新版本，而项目称目前只在 Linux 和 Node 26 上测试过，命令、API 和文件格式都可能改变。本文依据项目文档介绍，未实际运行或验证模拟结果。</p>

<p lang="en">The project also offers load simulation to help identify potential bottlenecks. It is early software: running it requires a WebGL-capable browser and Node.js 22.12 or later, while the project says it has only been tested on Linux with Node 26. Commands, the API, and the file format may change. This description is based on the project documentation; we have not run it or verified its simulation results.</p>
