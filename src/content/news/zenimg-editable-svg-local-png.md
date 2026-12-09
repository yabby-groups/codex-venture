---
category: "image"
summaryEn: "ZenIMG keeps architecture diagrams editable as SVG and exports them to PNG locally with Node.js and an installed renderer."
summaryZh: "ZenIMG 把架构图保留为可编辑的 SVG，再用 Node.js 和本地渲染器导出 PNG，方便下次改模块名或连线。"
tags: ["zenimg", "svg", "diagrams"]
titleEn: "ZenIMG keeps your diagram editable and exports the PNG locally"
titleZh: "ZenIMG 用 SVG 保留可编辑的架构图，在本地导出 PNG"
type: "open-source"
version: "Repository documentation reviewed 2026-12-09"
verified: "2026-12-10"
status: "current"
tested: false
project: "d4ac9e73d5b544360c063bfb01b4d5408bb69cdf139a4dade7bf2f1c0a9210d3"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-10T00:01:00+08:00"
sources: [{"title": "SamSeenX/ZenIMG", "url": "https://github.com/SamSeenX/ZenIMG"}]
---
<p lang="zh-CN">架构图里的服务改了名，只要改 SVG 源文件里的标签，就能重新导出 PNG。SamSeenX 的 ZenIMG 把这套流程交给支持 Agent Skills 的编程 Agent。README 以架构图和信息图为例，说明仓库配图先用 SVG 绘制，再在本地转成 PNG。</p>

<p lang="en">When a service gets renamed, you can edit its label in the SVG source and export a fresh PNG. SamSeenX’s ZenIMG gives coding agents that support Agent Skills a workflow for doing that. The README uses architecture diagrams and infographics as examples and says the repository’s illustrations were authored in SVG and rendered locally to PNG.</p>

<p lang="zh-CN">可以从一张模块名和连线经常变化的 README 配图开始，把 SVG 和发布用的 PNG 一起留在项目里。README 列出的本地转换条件是 Node.js 18 或更新版本，再配一个 SVG 渲染器，例如 resvg 或 rsvg-convert。转换无需调用云端图像生成 API。本文依据项目文档，编辑部未运行渲染。<a href="https://github.com/SamSeenX/ZenIMG">项目仓库</a></p>

<p lang="en">Start with a README diagram whose module names and connections change often. Keep the SVG alongside the PNG you publish. The README lists Node.js 18 or later and an SVG renderer such as resvg or rsvg-convert for local conversion. That conversion needs no cloud image-generation API. This account is based on the project documentation. We did not run the renderer. <a href="https://github.com/SamSeenX/ZenIMG">Project repository</a></p>
