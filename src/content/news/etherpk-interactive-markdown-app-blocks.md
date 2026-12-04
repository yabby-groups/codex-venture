---
category: "coding"
summaryEn: "EtherPK runs HTML and JavaScript from a fenced app block, keeping a small tool and its editable source in the same Markdown note."
summaryZh: "EtherPK 能原地运行 Markdown 代码块里的 HTML 和 JavaScript，让小工具和可编辑源码一起留在笔记里。"
tags: ["etherpk", "markdown", "interactive-notes"]
titleEn: "Keep an agent-built calculator and its source in one Markdown note"
titleZh: "把 Agent 写的小计算器连同源码留在 Markdown 里"
type: "insights"
version: "EtherPK documentation dated 2026-12-04"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-05T04:02:02+08:00"
sources: [{"title": "Show HN: Interactive Apps in Your Markdown Notes (EtherPK)", "url": "https://blog.etherpk.com/interactive-apps-in-your-markdown-notes"}]
---
<p lang="zh-CN">Agent 写了个以后还用得上的计算器，可以把 HTML 和 JavaScript 一起存在 EtherPK 笔记的 <code>app</code> 围栏代码块里。移开光标，原地就出现能操作的小工具。点「Edit code」会回到原来的代码块，改完再离开编辑区，应用会以修改后的代码从头运行。EtherPK 的发布文章展示了三个可运行示例，每个下面都附有源码。<a href="https://blog.etherpk.com/interactive-apps-in-your-markdown-notes">官方示例</a></p>

<p lang="en">If an agent writes a calculator you’ll want again, EtherPK can keep its HTML and JavaScript in a fenced <code>app</code> block inside the note. Move the cursor away and the tool appears in place. “Edit code” brings the source back, and leaving the edited block starts the app over with the new code. EtherPK’s announcement contains three runnable examples, each with its source underneath. <a href="https://blog.etherpk.com/interactive-apps-in-your-markdown-notes">Official examples</a></p>

<p lang="zh-CN">这种格式适合把小计算器、测验或图表和说明放在同一份笔记里。换到只把 <code>app</code> 当成普通代码块的 Markdown 阅读器时，仍能看到源码，交互则要靠支持该格式的环境。项目示例里的计数器也说明了一个日常限制：点「Run again」会从初始状态重新开始。本文依据发布文档，未测试其他阅读器。</p>

<p lang="en">The format keeps a small calculator, quiz or chart alongside the notes that explain it. A Markdown reader that treats <code>app</code> as an ordinary code fence will still show the source, while the interactive view depends on support for the format. The project’s counter example also illustrates what happens when you choose “Run again”: it starts from its initial state. This write-up is based on the announcement and does not test other readers.</p>
