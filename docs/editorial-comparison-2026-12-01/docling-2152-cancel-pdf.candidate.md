---
titleZh: PDF 转换超时后，Docling 2.152.0 可跳过排队的页面
titleEn: Docling 2.152.0 skips queued PDF pages when a conversion times out
summaryZh: 用支持取消的 docling-parse 后端转换 PDF 时，超时会跳过尚在排队的页面，已经开始解析的页面可以在后台跑完。
summaryEn: With a cancellation-capable docling-parse backend, a PDF conversion
  timeout now drops queued pages. Pages already being parsed can finish in the
  background.
published: "2026-11-24T15:01:03+08:00"
category: open-source
tags:
  - docling
  - rag
  - document-parsing
sources:
  - title: docling v2.152.0 release notes
    url: https://github.com/docling-project/docling/releases/tag/v2.152.0
updated: "2026-12-01"
---
<p lang="zh-CN">批量导入知识库时，如果一份大 PDF 达到转换时限，Docling 现在可以跳过这份文件里还没开始解析的页面。11 月 23 日发布的 Docling 2.152.0 加入了这一行为，前提是使用支持取消的多线程 docling-parse 后端。按 Peter Staar 的补丁说明，已经开始解析的页面可以在后台跑完，后端随后释放资源。<a href="https://github.com/docling-project/docling/releases/tag/v2.152.0">Docling 2.152.0 发布说明</a></p>

<p lang="en">When a large PDF hits its conversion timeout during a bulk knowledge-base import, Docling can now skip pages in that file that are still waiting to be parsed. Docling 2.152.0, released on November 23, adds this behavior when using the threaded docling-parse backend with cancellation support. Peter Staar’s patch notes that pages already being parsed can finish in the background, after which the backend releases their resources. <a href="https://github.com/docling-project/docling/releases/tag/v2.152.0">Docling 2.152.0 release notes</a></p>

<p lang="zh-CN">升级后，可以在批量导入中给一份多页 PDF 设置较短的转换时限（document_timeout），观察超时后排队页面是否跳过，以及已经开跑的页面何时完成。如果导入界面有「取消」按钮，还要另外确认它是否真的让 Docling 停止当前转换，以及应用如何处理队列里尚未提交给 Docling 的其他文件。</p>

<p lang="en">To check the upgrade, set a short per-document timeout (document_timeout) for a multipage PDF in a batch. After the timeout, check whether queued pages are skipped and when pages already in progress finish. If your import UI has a Cancel button, check separately whether it stops the active Docling conversion and how your app handles files it has yet to submit to Docling.</p>
