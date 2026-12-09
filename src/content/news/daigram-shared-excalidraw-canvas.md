---
category: "open-source"
summaryEn: "dAIgram lets a coding agent inspect its diagram by screenshot and gives people an editable source file they can commit alongside the code."
summaryZh: "dAIgram 让编码 Agent 截图检查架构图的布局，也能导出可编辑的源文件，随代码一起提交。"
tags: ["daigram", "excalidraw", "architecture-diagrams"]
titleEn: "dAIgram lets you edit an agent’s diagram on the same whiteboard"
titleZh: "Agent 画完架构图，你可以在 dAIgram 的同一块白板上接着改"
type: "open-source"
version: "Repository documentation reviewed 2026-12-09"
verified: "2026-12-09"
status: "current"
tested: false
project: "5991d3f57105fea365ccb65e4739fa0f10f2163eac6c778d96d6c645a7f17df0"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-09T22:00:55+08:00"
sources: [{"title": "joshuakosasih/dAIgram", "url": "https://github.com/joshuakosasih/dAIgram"}]
---
<p lang="zh-CN">用 dAIgram 画架构图时，编码 Agent 可以先在 Excalidraw 白板上生成节点和连线，再查看画布截图、调整布局。按项目 README 的描述，人也可以在同一画布上直接编辑或评论。要把图交给同事接着改，可以导出可编辑的 .excalidraw 文件，随代码一起提交，让图和实现走同一轮评审。</p>

<p lang="en">With dAIgram, a coding agent can draw nodes and connections on an Excalidraw whiteboard, then inspect a screenshot of the canvas and adjust the layout. The project README says people can edit or comment on that same canvas. To hand the diagram to a teammate, export the editable .excalidraw file and commit it alongside the code so both can go through the same review.</p>

<p lang="zh-CN">核心绘图在本地运行，要求 Node.js 20 或更高版本，无需账号或 API 密钥。需要发链接时，可选的分享功能默认会把加密场景上传到 excalidraw.com，也可改用自设实例。如果图要留在代码库里，本地导出就能完成交接。本文依据项目文档撰写，未运行工具。<a href="https://github.com/joshuakosasih/dAIgram">dAIgram 项目仓库</a></p>

<p lang="en">Core drawing runs locally on Node.js 20 or later and requires no account or API key. If you need a link, the optional share feature uploads an encrypted scene to excalidraw.com by default or to an instance you configure. A local export is enough for a handoff through the repository. This write-up is based on the project documentation and involved no hands-on testing. <a href="https://github.com/joshuakosasih/dAIgram">dAIgram repository</a></p>
