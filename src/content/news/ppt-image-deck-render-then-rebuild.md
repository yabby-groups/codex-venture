---
category: "open-source"
summaryEn: "The project renders slides as complete images first and offers a separate reconstruction path when native PowerPoint elements need to be editable."
summaryZh: "项目先把幻灯片渲染为整页图片，需要逐项编辑时再选择重建 PowerPoint 原生元素。"
tags: ["presentations", "image-generation", "open-source"]
titleEn: "ppt-image-deck renders slides first, then offers an editable rebuild"
titleZh: "ppt-image-deck 先生成整页图片，再选择是否重建可编辑幻灯片"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-25T04:00:16+08:00"
sources: [{"title": "Mor-Li/ppt-image-deck", "url": "https://github.com/Mor-Li/ppt-image-deck"}]
---
<p lang="zh-CN">演示文稿先逐页生成整张图片，确认视觉效果后，再决定是否重建成可编辑的文本和形状：<a href="https://github.com/Mor-Li/ppt-image-deck">ppt-image-deck</a> 将这两个步骤分开。项目作者描述的流程从逐页脚本、图表和照片开始，经过整页渲染与放大检查，组装成带页码和演讲者备注的 PowerPoint。</p>

<p lang="en">Generate each slide as a complete image, approve the look, then decide whether to rebuild it with editable text and shapes: <a href="https://github.com/Mor-Li/ppt-image-deck">ppt-image-deck</a> separates those steps. Its author describes a workflow that starts with slide scripts, charts and photos, then renders and inspects each page before assembling a PowerPoint with slide numbers and speaker notes.</p>

<p lang="zh-CN">图片页适合接受整页视觉结果的场景；需要逐项修改时，项目提供逐页重建原生元素的可选流程，这意味着额外工作。README 要求 Python 3.10 以上和 uv；导出 PDF 或对可编辑版本进行视觉对照还需要 Bash，以及 macOS 上的 LibreOffice 或 Microsoft PowerPoint。项目展示了中英文示例，但本站未运行验证其效果。</p>

<p lang="en">Image slides suit cases where the whole rendered page can be accepted as-is. For later element-by-element editing, the project offers an optional per-slide reconstruction into native objects, with additional work. The README requires Python 3.10 or later and uv; PDF export and visual comparison of editable slides additionally require Bash and either LibreOffice or Microsoft PowerPoint on macOS. The repository shows English and Chinese examples, but we have not run them.</p>
