---
category: "image"
summaryEn: "Nemotron-Labs-VisualCreation gives raster assets and editable structure a shared rendering workflow, a design suited to projects with recurring text and layout edits."
summaryZh: "Nemotron-Labs-VisualCreation 让像素素材与可编辑结构共用渲染流程，为需要反复改字和调整版式的设计提供了一种做法。"
tags: ["visual-generation", "design-workflows", "editable-layouts"]
titleEn: "Nemotron’s visual creation framework keeps layout editable alongside generated images"
titleZh: "Nemotron 视觉生成框架把插画和可编辑版式放进同一流程"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-11-29T04:31:44+08:00"
sources: [{"title": "Nemotron-Labs-VisualCreation: Pixel as Code for Agentic Visual Creation", "url": "https://arxiv.org/abs/2611.31358"}]
---
<p lang="zh-CN">同一张海报做多语言版本时，标题和版式往往要反复改，插画却可以复用。Nemotron-Labs-VisualCreation 预印本把这两类内容放进同一套生成与渲染流程。作者用离散视觉词元表示像素图，用程序表示矢量图、网页和文档等结构化产物。两种表示共享生成和渲染接口，框架可以借助渲染结果，对可编辑产物或混合产物做定向修补。</p>

<p lang="en">When a poster needs multiple language versions, its headline and layout often need several revisions while the illustration can be reused. The Nemotron-Labs-VisualCreation preprint brings those two kinds of content into a shared generation and rendering workflow. The authors represent raster images with discrete visual tokens and structured artifacts such as vector graphics, webpages, and documents with programs. A shared interface lets the framework use rendered output to guide targeted fixes in editable or hybrid artifacts.</p>

<p lang="zh-CN">给设计工具出一道贴近实际的验收题，可以先保留插画作为独立像素素材，把标题、版式和常改的矢量组件保留为可编辑结构，再换上一句更长的译文，看看能否只修改文字和受影响的布局后重新渲染。这是从论文架构推导出的工作流检查办法。预印本描述的是研究框架。</p>

<p lang="en">A practical test for a design tool is to keep the illustration as a separate raster asset and retain the headline, layout, and frequently revised vector components as editable structure. Then substitute a longer translation and see whether you can update the text and affected layout before rendering again. That workflow check follows from the architecture described in the research preprint.</p>
