---
category: "open-source"
summaryEn: "The local open-source tool lets coding agents edit SVG elements by ID, inspect their positions at a chosen timestamp with a grid overlay, and hand the same SVG back to the creator for further edits."
summaryZh: "这个本地开源工具让编程 Agent 按 ID 修改 SVG 元素，在指定时间点用网格截图检查位置，再把同一份 SVG 交回给创作者继续编辑。"
tags: ["rekix", "svg", "mcp", "animation"]
titleEn: "rekix lets coding agents inspect a logo animation frame at 1.2 seconds"
titleZh: "rekix 让编程 Agent 检查 Logo 动画第 1.2 秒的画面"
type: "open-source"
version: "Project README and MIT license reviewed 2026-11-30"
verified: "2026-11-30"
status: "current"
tested: false
project: "4e76d48e2bc276bef2e8d3d6ac2640f9ab997f645620b1a3cf279b4afbd0d3b0"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-11-30T08:15:48+08:00"
sources: [{"title": "nadeeshafdo/rekix", "url": "https://github.com/nadeeshafdo/rekix"}]
---
<p lang="zh-CN">做一段 Logo 动画时，可以让编程 Agent 停在第 1.2 秒，截一张带坐标网格的图，检查图形是否落在预期位置。rekix 是一个在本地运行的二维矢量设计与动画 MCP 服务。项目 README 用 Logo 动画举例，让 Agent 分别查看起始帧和第 1.2 秒，再导出 MP4。PNG 快照还可标出元素的边界框，方便定位偏移的是哪个元素。<a href="https://github.com/nadeeshafdo/rekix">项目 README</a></p>

<p lang="en">While making a logo animation, a coding agent can jump to 1.2 seconds and take a snapshot with a coordinate grid to check whether the artwork is where it should be. rekix is a local MCP server for 2D vector design and animation. Its README uses a logo reveal to illustrate the workflow: inspect the opening frame and the frame at 1.2 seconds, then export an MP4. PNG snapshots can also label element bounding boxes to help pinpoint what shifted. <a href="https://github.com/nadeeshafdo/rekix">Project README</a></p>

<p lang="zh-CN">画布本身是一份独立的 <code>.rekix.svg</code> 文件。Agent 可以按元素 ID 修改某个图形，创作者也能接手同一份 SVG 继续编辑。README 展示了项目作者用 rekix 制作并导出的一支 64 秒宣传片的开场。项目采用 MIT 许可证，本文依据仓库文档整理，运行和导出效果以作者展示为据。<a href="https://github.com/nadeeshafdo/rekix">项目仓库</a></p>

<p lang="en">The canvas is a standalone <code>.rekix.svg</code> file. The agent can edit a specific shape by its element ID, and the creator can pick up the same SVG and keep editing. The README shows the opening of a 64-second promotional video that the project author made and exported with rekix. The project uses the MIT license. This account draws on the repository documentation and the author’s demo. <a href="https://github.com/nadeeshafdo/rekix">Project repository</a></p>
