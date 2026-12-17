---
category: "agents"
summaryEn: "Duckeye’s documented commands offer a way to inspect a document’s outline and retrieve relevant sections before handing text to an agent."
summaryZh: "Duckeye 的文档给出一组先看目录、再取相关章节的命令，适合需要缩小 Agent 阅读范围的场景。"
tags: ["duckeye", "agents", "document-reading"]
titleEn: "A way to give an agent the relevant section of a long document"
titleZh: "先看目录再取章节：让 Agent 少读一整份长文档"
type: "insights"
version: "0.28.0"
verified: "2026-12-17"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-17T12:00:39+08:00"
sources: [{"title": "duckeye", "url": "https://github.com/teaguesterling/duckeye/blob/main/skills/duckeye/SKILL.md"}]
---
<p lang="zh-CN">让 Agent 查长文档时，Duckeye 的<a href="https://github.com/teaguesterling/duckeye/blob/main/skills/duckeye/SKILL.md">官方 Skill 文档</a>建议先用 <code>duckeye -T FILE</code> 查看标题结构，再用 <code>duckeye -s 'term' FILE</code> 找到包含关键词的最内层章节，或用 <code>duckeye -S 'Section' FILE</code> 取出指定章节及其子章节。这样可以先定位，再把相关片段交给 Agent。</p>

<p lang="en">When an agent needs to consult a long document, Duckeye’s <a href="https://github.com/teaguesterling/duckeye/blob/main/skills/duckeye/SKILL.md">official skill documentation</a> suggests starting with <code>duckeye -T FILE</code> to inspect its heading structure. Use <code>duckeye -s 'term' FILE</code> to find the innermost sections containing a term, or <code>duckeye -S 'Section' FILE</code> to retrieve a named section and its children. The sequence helps narrow down what to pass to the agent.</p>

<p lang="zh-CN">同一份资料也给出了代码查询示例：<code>duckeye -n -Q '.func#parse' FILE</code> 按选择器查找函数并显示文件行号。<code>-S</code> 和 <code>-s</code> 没有匹配时会以状态码 1 退出；短文件则可直接全文读取。这些用法来自项目的 0.28.0 版 Skill 文档，本文未运行验证，也没有核实安装方式或 Agent 平台权限。</p>

<p lang="en">The same document gives a code example: <code>duckeye -n -Q '.func#parse' FILE</code> selects a function and displays file line numbers. Both <code>-S</code> and <code>-s</code> exit with status 1 when nothing matches; for a short file, the document recommends reading it whole. These examples come from the project’s version 0.28.0 skill documentation. We have not run them or verified installation and agent-platform permissions.</p>
