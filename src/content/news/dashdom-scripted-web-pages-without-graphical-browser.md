---
category: "open-source"
summaryEn: "DashDOM’s documentation describes a way to run page scripts and expose the updated DOM without graphical rendering; target-site compatibility remains a practical check."
summaryZh: "DashDOM 的文档介绍了无图形渲染地执行网页脚本、读取更新后 DOM 的方式；使用前仍需验证目标网站的兼容性。"
tags: ["browser-automation", "dom", "agents"]
titleEn: "DashDOM runs page scripts without a graphical browser"
titleZh: "DashDOM 不开图形浏览器，也能执行网页脚本并读取 DOM"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-30T02:00:03+08:00"
sources: [{"title": "DattaDhebe/dashdom", "url": "https://github.com/DattaDhebe/dashdom"}]
---
<p lang="zh-CN">想让 Agent 读取网页脚本更新后的内容，却不需要图形界面时，<a href="https://github.com/DattaDhebe/dashdom">DashDOM</a> 提供了一个值得考察的选择。项目 README 称，它用 QuickJS 执行页面脚本并提供更新后的 DOM，也就是网页内容的结构化表示；开发者可以通过 JSON CLI、Rust 库或本地 MCP 接入。</p>

<p lang="en">For an agent that needs to read a page after its scripts update it, but does not need a graphical interface, <a href="https://github.com/DattaDhebe/dashdom">DashDOM</a> is an option to investigate. Its README says it runs page scripts with QuickJS and exposes the updated DOM, the structured representation of a page. Developers can use it through a JSON CLI, a Rust library, or local MCP.</p>

<p lang="zh-CN">项目将 v1.0.0 描述为无需另装浏览器、模型账号或 API 密钥的单个可执行文件，但这不意味着它能替代完整浏览器处理所有网站。README 自报的 100 个公开网站静态 HTML 检查并非全部通过；采用前应在目标网站上验证。以上为文档介绍，尚未独立运行测试。</p>

<p lang="en">The project describes v1.0.0 as a single executable that needs no separate browser, model account, or API key, but it should not be assumed to replace a full browser on every site. The README reports that its static HTML checks across 100 public sites did not all pass; verify it against the sites you need before adopting it. This is a documentation-based account, not an independent test.</p>
