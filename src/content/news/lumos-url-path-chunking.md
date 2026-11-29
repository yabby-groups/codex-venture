---
category: "coding"
summaryEn: "Lumos uses the longest matching URL path to select a parser configuration, so a forum section and a documentation directory can have their own chunk sizes and overlaps."
summaryZh: "Lumos 用匹配到的最长 URL 路径选择解析配置，让论坛板块和文档目录可以分别设置文本块大小及重叠量。"
tags: ["chrome", "ollama", "rag"]
titleEn: "Lumos lets you tune webpage chunking by URL path"
titleZh: "Lumos 让网页问答按 URL 路径调整切块"
type: "insights"
version: "Lumos README as of 2026-11-29"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-11-30T04:02:18+08:00"
sources: [{"title": "Show HN: Lumos, a local LLM Chrome extension", "url": "https://github.com/andrewnguonly/Lumos"}]
---
<p lang="zh-CN">同一个网站的论坛长帖和技术文档，可以用不同的切块设置。Andrew Nguonly 的 Chrome 扩展 Lumos 在 README 里给出的规则是，网页同时匹配多份解析配置时，采用 URL 路径最长的那一份。这样就能给网站设一套默认值，再为某个讨论区或文档目录单独调整。</p>

<p lang="en">A long forum thread and a documentation page on the same site can use different chunking settings. The README for Andrew Nguonly’s Lumos Chrome extension says that when multiple parser configurations match a page, the longest matching URL path wins. That lets you set a site-wide default and override it for a discussion section or documentation directory.</p>

<p lang="zh-CN">README 的 Content Parser Config 一节列出两个以字符计的设置。<code>chunkSize</code> 控制进入检索索引的文本块大小，<code>chunkOverlap</code> 控制相邻块保留多少重复内容。如果答案常跨过分块边界，可以在对应目录里单独调整重叠量，再用同一问题比较检索结果。扩展文档指向 Chrome 的「加载已解压的扩展程序」方式，推理还需要本机运行 Ollama 服务。本文依据 README 撰写，未安装扩展或测试参数效果。<a href="https://github.com/andrewnguonly/Lumos">Lumos 项目仓库</a></p>

<p lang="en">The README’s Content Parser Config section lists two settings measured in characters. <code>chunkSize</code> controls the size of the text chunks indexed for retrieval, and <code>chunkOverlap</code> controls how much text adjacent chunks share. If answers often span a chunk boundary, try changing the overlap for that directory and comparing retrieval results with the same question. The docs point to Chrome’s Load unpacked option, and inference requires a local Ollama service. This article is based on the README. We did not install the extension or test the settings. <a href="https://github.com/andrewnguonly/Lumos">Lumos repository</a></p>
