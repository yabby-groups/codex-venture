---
category: "open-source"
summaryEn: "Ghosthand connects MCP-compatible agents to Chrome and Firefox with a visible cursor, but navigation and background tabs impose practical limits."
summaryZh: "Ghosthand 用可见光标连接 MCP Agent 与 Chrome、Firefox；页面导航和后台标签页操作有具体限制。"
tags: ["browser-automation", "mcp", "open-source"]
titleEn: "Ghosthand lets you watch an AI agent move the browser cursor"
titleZh: "让 AI 操作网页时，Ghosthand 把鼠标动作显示出来"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-22T06:00:42+08:00"
sources: [{"title": "0xweird0/ghosthand", "url": "https://github.com/0xweird0/ghosthand"}]
---
<p lang="zh-CN">想看见 AI 在网页上做了什么，Ghosthand 提供了一种可观察的操作方式：项目作者称，支持 MCP 的 Agent 可以通过本地桥读取页面的精简文本，再用屏幕上可见的光标点击、输入、拖拽或绘制。Chrome 需要安装扩展，Firefox 则使用内置支持。</p>

<p lang="en">Ghosthand gives people a way to watch an AI agent operate a web page. According to its author, an MCP-compatible agent can use a local bridge to read a compact text representation of the page, then click, type, drag or draw with a visible cursor. Chrome requires an extension; Firefox uses built-in support.</p>

<p lang="zh-CN">项目要求 Node.js 和 npm，以及 Chrome 或其他 Chromium 浏览器 121 及以上版本，或 Firefox 128 及以上版本。页面导航后，原有元素引用会失效，需要重新获取快照；点击或拖拽后台标签页时，浏览器会先将该标签页切到前台。项目采用 MIT 许可证；以上能力和限制来自 <a href="https://github.com/0xweird0/ghosthand">Ghosthand 文档</a>，未经实际运行验证。</p>

<p lang="en">The project requires Node.js and npm, plus Chrome or another Chromium-based browser version 121 or later, or Firefox 128 or later. Element references expire after navigation, so the agent needs a fresh snapshot. A click or drag on a background tab brings that tab to the foreground first. The project is MIT-licensed; these capabilities and limits come from the <a href="https://github.com/0xweird0/ghosthand">Ghosthand documentation</a> and have not been tested by the editorial team.</p>
