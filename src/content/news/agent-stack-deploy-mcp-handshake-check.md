---
category: "open-source"
summaryEn: "The project says its verify function checks an MCP handshake and tool list, giving developers a preliminary connection check after setup."
summaryZh: "项目称其 verify 功能会检查 MCP 握手和工具列表，为配置后的连通性提供初步检查。"
tags: ["mcp", "cli"]
titleEn: "Check an MCP server’s handshake and tool list with agent-stack-deploy"
titleZh: "接入 MCP 服务器后，用 agent-stack-deploy 检查握手和工具列表"
type: "open-source"
version: "README reviewed 2026-12-31"
verified: "2027-01-01"
status: "current"
tested: false
project: "5225c8b35d5804fe089630b7d889fd6d7273f7785011194790afb8c06895dce7"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2027-01-01T00:00:16+08:00"
sources: [{"title": "Airea2026/agent-stack-deploy", "url": "https://github.com/Airea2026/agent-stack-deploy"}]
---
<p lang="zh-CN">MCP 服务器接好后，agent-stack-deploy 提供一个初步检查：项目 README 称，CLI 的 verify 功能会执行 initialize 和 tools/list 握手，并报告工具数量、schema 大小和启动时间。能获取工具列表，有助于确认服务器响应；这并不能证明每个工具都能完成实际任务。</p>

<p lang="en">After connecting an MCP server, agent-stack-deploy offers a preliminary check. Its README says the CLI’s verify function performs an initialize and tools/list handshake, then reports the tool count, schema size and startup time. Getting a tool list helps establish that the server responds; it does not prove that each tool can complete a real task.</p>

<p lang="zh-CN">项目还用 JSON 配方描述上游 npm 包、固定版本和所需输入，并在运行时通过 npx 获取上游包。README 称免费入门配方可用于接入 AI 客户端；仓库自身代码和文档采用 MIT 许可，付费 Deploy Kit 则另有专有许可。以上是文档介绍，未经实际运行验证。<a href="https://github.com/Airea2026/agent-stack-deploy">查看项目</a>。</p>

<p lang="en">The project also uses JSON recipes to describe upstream npm packages, pinned versions and required inputs, fetching the upstream packages through npx at runtime. The README says free starter recipes can connect servers to AI clients. The repository’s own code and documentation use the MIT license; the paid Deploy Kit has a separate proprietary license. These details come from the documentation and have not been tested here. <a href="https://github.com/Airea2026/agent-stack-deploy">View the project</a>.</p>
