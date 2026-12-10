---
category: "open-source"
summaryEn: "ParaDoc places each Simplified Chinese page beside its English source in the reading sequence. The authors’ first-pass failure counts show where human review fits."
summaryZh: "ParaDoc 把简体中文译页插在对应英文原页之后。项目方公布的首轮失败页数，也给出了逐页复核的理由。"
tags: ["pdf", "translation", "coding-agents"]
titleEn: "ParaDoc puts each Chinese PDF page one flip from the English original"
titleZh: "ParaDoc 把英文 PDF 译成中文，翻一页就能核对原文"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-11T00:00:53+08:00"
sources: [{"title": "gavinisagi/paradoc", "url": "https://github.com/gavinisagi/paradoc"}]
---
<p lang="zh-CN">ParaDoc 0.1.0 可以把英文 PDF 做成简体中文版，也可以生成英中交错版。交错版把每张译页放在对应的英文原页之后，读到可疑的图注或脚注，翻一页就能找回原文。按项目文档，默认由 Claude Code、Codex 或其他能运行终端命令的 Agent 完成翻译，本地程序负责提取文档结构和排版。原文件要有文字层，扫描件需先做文字识别。</p>

<p lang="en">ParaDoc 0.1.0 produces a Simplified Chinese PDF and can also make an interleaved edition, placing each translated page immediately after its English original. That puts a questionable caption or footnote one page away from the source. In the documented workflow, Claude Code, Codex, or another agent with terminal access translates the text, while local software extracts the document structure and handles layout. Scanned PDFs need optical character recognition first.</p>

<p lang="zh-CN">项目方的样张里，《The Scaling Era》有一页流程图，译后的标签仍各自对应原来的箭头。作者也披露，两份独立样章首轮分别有 23 页中的 12 页、36 页中的 24 页未通过。审译前可以先看样张，再用交错版复核自己文档中最容易错位的标注，以及跨页续句。这篇快讯依据项目文档，未运行工具。<a href="https://github.com/gavinisagi/paradoc">ParaDoc 仓库与样张</a></p>

<p lang="en">In a sample flowchart from <em>The Scaling Era</em>, the translated labels still line up with their respective arrows. The project authors also report that 12 of 23 pages and 24 of 36 pages failed the first pass in two separate sample chapters. The gallery is a starting point. On your own document, use the interleaved copy to check labels that could shift and sentences that continue across pages. This coverage is based on the project documentation, without running the tool. <a href="https://github.com/gavinisagi/paradoc">ParaDoc repository and samples</a></p>
