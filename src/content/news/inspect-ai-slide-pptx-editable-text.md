---
category: "coding"
summaryEn: "A PPTX archive can reveal whether visible words are stored as text or baked into an image. Here is a practical check based on UseCaseBench’s reported export inspection."
summaryZh: "把 PPTX 当作压缩包查看，可以初步判断可见文字是否藏在图片中。根据 UseCaseBench 的导出检查，整理一套交付前的核对方法。"
tags: ["pptx", "ai-slides", "editable-text"]
titleEn: "Check Whether AI Slide Text Is Editable Before You Deliver"
titleZh: "交付 AI 幻灯片前，拆开 PPTX 检查文字能否编辑"
type: "tutorials"
version: "UseCaseBench 2026-12-19 test; report published 2026-12-30"
verified: "2026-12-30"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-30T16:05:13+08:00"
sources: [{"title": "We unzipped the .pptx files from 5 AI slide tools and found 4 completely different shortcuts", "url": "https://dev.to/usecasebench/we-unzipped-the-pptx-files-from-5-ai-slide-tools-and-found-4-completely-different-shortcuts-57oc"}]
---
<p lang="zh-CN">幻灯片上看得见的文字，未必是可以修改的文字。UseCaseBench 报告称，在一次将六格海报转换为幻灯片的测试中，Canva Cora 导出的六页共用一张原图，通过裁切显示不同区域；其中三个可见的英文标记没有出现在可编辑的 XML 中。交付前检查 PPTX 内部，可以帮你发现这类图片文字和裁切问题。</p>

<p lang="en">Text visible on a slide is not necessarily editable. UseCaseBench reported that, in one test converting a six-panel poster into slides, Canva Cora’s export reused one source image across six slides and cropped it differently on each page. Three visible English labels did not appear in the editable XML. Inspecting a PPTX before delivery can help uncover image-based text and cropping problems.</p>

<h2><span lang="zh-CN">检查文字和图片</span><span lang="en">Check the text and images</span></h2>

<p lang="zh-CN">先保留一份原始文件，再用支持 ZIP 格式的解压工具打开 PPTX 的副本。查看 <code>ppt/media/</code> 中的图片，以及 <code>ppt/slides/</code> 中各页的 XML。搜索你需要接收者修改的具体文字：如果它只显示在图片里，却没有出现在幻灯片 XML 中，就不能把它当作已确认的可编辑文字。</p>

<p lang="en">Keep the original file, then open a copy of the PPTX with a ZIP-capable archive tool. Inspect the images in <code>ppt/media/</code> and the slide XML files in <code>ppt/slides/</code>. Search for the specific words the recipient needs to change: if they appear only in an image and not in the slide XML, do not count them as confirmed editable text.</p>

<p lang="zh-CN">再逐页查看图片边缘和裁切效果，尤其是编号、标志和靠近边界的文字。UseCaseBench 在该次导出中观察到了被切断的编号和标志。XML 搜索只是初筛：即使找到了文字，也应在演示软件中实际选中并修改，确认对象能按交付要求使用。</p>

<p lang="en">Then inspect image edges and crops on every slide, especially numbers, logos and text near a boundary. UseCaseBench observed clipped numbers and logos in that export. An XML search is only a first pass: even when you find the text, select and edit it in presentation software to confirm that the object works for the intended handoff.</p>

<p lang="zh-CN">这项检查方法来自 <a href="https://dev.to/usecasebench/we-unzipped-the-pptx-files-from-5-ai-slide-tools-and-found-4-completely-different-shortcuts-57oc">UseCaseBench 的公开报告</a>，不是本站实测。作者于 2026 年 12 月 19 日用同一张合成海报和同一提示词测试了五款工具，每款只运行一次；其中 Genspark 免费版无法下载 PPTX。结果说明需要检查具体导出文件，不能据此推断这些产品的所有输出都采用相同方式。</p>

<p lang="en">This inspection approach draws on <a href="https://dev.to/usecasebench/we-unzipped-the-pptx-files-from-5-ai-slide-tools-and-found-4-completely-different-shortcuts-57oc">UseCaseBench’s published report</a>; it is not an editorial test. On December 19, 2026, the authors tried five tools with the same synthetic poster and prompt, once per tool. Genspark’s free tier did not allow a PPTX download. The result is a reason to inspect each export, not evidence that every output from these products is built the same way.</p>
