---
category: "open-source"
summaryEn: "Folio keeps its wiki in Git and opens the same pages to browser collaboration and agent edits. Its public demo offers a way to try the browser workflow with sample content."
summaryZh: "Folio 把 Wiki 存在 Git 中，让同事在浏览器协作，也让 Agent 读写同一批页面。公开演示可以先用样例内容试编辑流程。"
tags: ["folio", "git", "documentation", "mcp"]
titleEn: "Folio gives teammates and coding agents two ways to edit the same Git-backed wiki"
titleZh: "Folio 让同事和编码 Agent 共用一份存在 Git 里的 Wiki"
type: "insights"
version: "Git-backed wiki workflow documented on 2026-12-10"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-11T00:03:03+08:00"
sources: [{"title": "Show HN: FolioWiki – LLM wiki in Git with real-time editing and MCP for agents", "url": "https://github.com/evergreen-it-dev/folio"}]
---
<p lang="zh-CN">如果团队的项目文档放在 Git 里，Folio 给它加了一个浏览器编辑入口。Evergreen 和 Folio 贡献者的项目 README 介绍了这个设计：Wiki 内容存放在 Git 中，产品或测试同事可以在浏览器里实时协作，编码 Agent 则通过 MCP 接口读写同一批页面。对已经把文档放在 /docs 的团队，值得先看的就是浏览器能不能满足同事日常改文档的需要。</p>

<p lang="en">Folio adds a browser editor to project documentation stored in Git. The project README describes how the pieces fit together. Product and QA teammates can edit together in real time in the browser, and coding agents can read and write the same pages through an MCP connection. If your team already keeps docs in a /docs folder, the first thing to check is whether the browser editor suits the people who update them day to day.</p>

<p lang="zh-CN">可以用样例文档试公开演示里的编辑流程，再决定是否评估自托管。README 说明演示使用共享登录，每 24 小时重置，适合放临时样例。项目采用 MIT 许可。本文依据项目文档，未运行演示或验证现有仓库接入、Agent 写入权限及提交粒度。<a href="https://github.com/evergreen-it-dev/folio">Folio 官方仓库与演示入口</a></p>

<p lang="en">Use sample text to see how editing feels in the public demo before evaluating a self-hosted setup. The README says the demo has a shared login and resets every 24 hours, so use disposable content. Folio is MIT-licensed. This write-up is based on the project docs. We haven’t run the demo or verified how existing repositories connect, how agent write access is scoped, or how edits are grouped into commits. <a href="https://github.com/evergreen-it-dev/folio">Official Folio repository and demo link</a></p>
