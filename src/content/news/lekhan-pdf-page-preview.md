---
category: "coding"
summaryEn: "Lekhan exports one image per PDF page and accepts an expected page count, giving you two checks before sending an agent-generated document."
summaryZh: "Lekhan 可指定预期页数，并把 PDF 每页导成一张 PNG。发出提案前，可以检查页数，也可以看看表格是否被裁掉。"
tags: ["lekhan", "pdf", "document-review"]
titleEn: "Lekhan turns every PDF page into an image you can check"
titleZh: "Agent 做完 PDF，Lekhan 先把每一页导成图"
type: "insights"
version: "README reviewed 2026-12-05"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-06T16:03:44+08:00"
sources: [{"title": "Show HN: Lekhan – an agent skill that makes print-ready PDFs", "url": "https://github.com/nayan-kunwar/lekhan-pdf-skill"}]
---
<p lang="zh-CN">让 Agent 做一页提案，拿到 PDF 后可以先数页，再看页。Nayan Kunwar 的 Lekhan 用无头 Chromium 将独立的 HTML 和 CSS 打印为 PDF，再把成品逐页导出为 PNG。仓库的渲染示例还接受预期页数。做单页提案时，可以把预期值设为一页，再打开预览检查表格有没有越过页边。</p>

<p lang="en">When an agent makes a one-page proposal, check the page count and then look at the page. Nayan Kunwar’s Lekhan uses headless Chromium to print self-contained HTML and CSS to PDF, then exports each finished page as a PNG. The repository’s rendering example also accepts an expected page count. For a one-pager, set that expectation to one and open the preview to see whether the table fits.</p>

<p lang="zh-CN">仓库对两种文档采用不同的分页方式。提案和报告等需要排版的文档，可以用模板给每张纸指定一个页面容器。Markdown 草稿则由 Chromium 自动分页。文档列出的运行条件包括 Python 3.10 或更新版本，以及通过 Playwright 提供的 Chromium。本文依据项目文档，未运行渲染。<a href="https://github.com/nayan-kunwar/lekhan-pdf-skill">项目仓库</a></p>

<p lang="en">The repository describes two ways to handle pagination. Designed documents such as proposals and reports can use the template to assign a page container to each sheet. For Markdown drafts, Chromium decides where the pages break. The documented requirements include Python 3.10 or later and Chromium through Playwright. We reviewed the project documentation without running the renderer. <a href="https://github.com/nayan-kunwar/lekhan-pdf-skill">Project repository</a></p>
