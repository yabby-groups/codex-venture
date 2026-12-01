---
category: "open-source"
summaryEn: "Docling v2.155.0 adds MLX support for two Granite Docling v2 presets. Use a page with spanning headers to check whether table values stay attached to the right labels before indexing."
summaryZh: "Docling v2.155.0 新增两种支持 MLX 的 Granite Docling v2 预设。把 PDF 批量导入知识库前，可以先用一页跨列表头检查转换后数值和标签是否仍然对应。"
tags: ["docling", "mlx", "pdf", "rag"]
titleEn: "Docling adds MLX presets for trying complex PDF tables on a Mac"
titleZh: "Docling 新增 MLX 预设，可在 Mac 上试转复杂 PDF 表格"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-01T10:00:11+08:00"
sources: [{"title": "v2.155.0", "url": "https://github.com/docling-project/docling/releases/tag/v2.155.0"}, {"title": "README", "url": "https://api.github.com/repos/docling-project/docling/readme"}]
---
<p lang="zh-CN">用 Apple Silicon Mac 把表格型 PDF 导入知识库前，可以先拿一页跨列表头试转换，看看每个数值还归不归原来的表头。Docling 在 11 月 30 日发布的 v2.155.0 中加入了支持 MLX 的 Granite Docling v2 预设，提供 500M 和 2B 两种规格。发布说明还列出了基于裁剪的版面处理路径。<a href="https://github.com/docling-project/docling/releases/tag/v2.155.0">发布说明</a></p>

<p lang="en">Before feeding table-heavy PDFs into a knowledge base on an Apple Silicon Mac, try converting a page with headers that span multiple columns. Check whether each value still falls under the right header. Docling v2.155.0, released on November 30, adds Granite Docling v2 presets in 500M and 2B sizes with MLX support. The release notes also list a crop-based layout path. <a href="https://github.com/docling-project/docling/releases/tag/v2.155.0">Release notes</a></p>

<p lang="zh-CN">项目 README 给出的 Python 入口是 <code>DocumentConverter</code>，可接收本地文件路径或 URL。试样时，挑一组容易错位的数据，在准备送入检索系统的输出里核对行名、列名和数值是否仍然对应。这是决定要不要批量导入的一个检查点。两种预设的速度和表格保真度仍需在自己的样本上验证。<a href="https://api.github.com/repos/docling-project/docling/readme">官方 README</a></p>

<p lang="en">The project README shows <code>DocumentConverter</code> as the Python entry point, accepting a local path or URL. Pick a value that would be easy to assign to the wrong cell and check whether its row label and column header still match in the output you plan to index. Use that check to decide whether to proceed with a batch import. Measure conversion speed and table fidelity for both presets on your own samples. <a href="https://api.github.com/repos/docling-project/docling/readme">Official README</a></p>
