---
category: "open-source"
summaryEn: "The Node.js library renders tables and charts as phone-sized PNGs without a browser, offering chatbot developers a way around awkward Markdown formatting."
summaryZh: "这个 Node.js 库无需浏览器即可将表格和图表渲染成手机尺寸的 PNG，帮聊天机器人避开 Markdown 表格排版问题。"
tags: ["node-js", "chatbots", "png"]
titleEn: "rich-reply turns chatbot tables into phone-sized images"
titleZh: "rich-reply 把聊天机器人表格转成手机尺寸图片"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-25T06:00:53+08:00"
sources: [{"title": "digows/rich-reply", "url": "https://github.com/digows/rich-reply"}]
---
<p lang="zh-CN">聊天机器人要在 WhatsApp、Telegram 等渠道发送表格时，可以先用 <a href="https://github.com/digows/rich-reply">rich-reply</a> 把内容渲染成适合手机查看的 PNG，避免 Markdown 表格显示成一排排竖线。项目 README 还列出了列表、状态卡以及柱状图、折线图和饼图等输出。</p>

<p lang="en">When a chatbot needs to send a table over WhatsApp, Telegram, or another messaging channel, <a href="https://github.com/digows/rich-reply">rich-reply</a> can render it as a phone-sized PNG instead of leaving readers with rows of Markdown pipes. The project README also lists support for lists, status cards, bar charts, line charts, and pie charts.</p>

<p lang="zh-CN">按项目文档，渲染在 Node.js 进程内完成：Satori 负责布局，Apache ECharts 负责图表，resvg 负责栅格化；运行时不需要浏览器或网络。开发者可通过 <code>npm install rich-reply</code> 安装。图片适合保留排版，但内容不像文本那样可直接复制；这里依据文档介绍，未进行运行测试。项目代码采用 MIT 许可证，随包提供的字体和表情符号各有许可证。</p>

<p lang="en">According to the documentation, rendering happens inside the Node.js process: Satori handles layout, Apache ECharts handles charts, and resvg rasterizes the result. The project says it needs neither a browser nor network access at runtime. Install it with <code>npm install rich-reply</code>. Images preserve the layout, though their contents cannot be copied directly like text. This description is based on the documentation; we did not run the library. The project uses the MIT license, while bundled fonts and emoji retain their own licenses.</p>
