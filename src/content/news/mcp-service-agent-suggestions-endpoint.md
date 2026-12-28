---
category: "coding"
summaryEn: "A service maintainer describes capturing agent suggestions as backlog items and using one to add a performance widget to a task dashboard."
summaryZh: "一位服务维护者分享了如何把 Agent 的建议留作待办，并据此为任务面板增加性能统计组件。"
tags: ["mcp", "agents", "developer-tools"]
titleEn: "Give agents a way to suggest missing MCP tools"
titleZh: "给 MCP 服务加个入口，让 Agent 提出工具需求"
type: "stories"
version: "2026-12-27"
verified: "2026-12-28"
status: "current"
tested: false
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-28T16:11:23+08:00"
sources: [{"title": "Give your MCP service a suggestions endpoint", "url": "https://blog.ragg.uk/posts/give-your-mcp-server-a-suggestions-endpoint"}]
---
<p lang="zh-CN">当 Agent 在任务中发现工具缺少某项能力时，可以让它把需求交还给服务维护者。ragmondo 在 2026 年 12 月 27 日的<a href="https://blog.ragg.uk/posts/give-your-mcp-server-a-suggestions-endpoint">文章</a>中提出，为 MCP 服务增加一个接收建议的入口，把建议保存为文本、数据库记录或待办事项，供后续迭代时考虑。MCP 服务在这里是 Agent 调用工具和获取服务能力的接口。</p>

<p lang="en">When an agent finds a missing capability during a task, it can send the request back to the service maintainer. In a <a href="https://blog.ragg.uk/posts/give-your-mcp-server-a-suggestions-endpoint">post published December 27, 2026</a>, ragmondo proposes adding a suggestions endpoint to an MCP service and saving the submissions as text, database records, or backlog items for a later iteration. Here, the MCP service is the interface through which the agent calls tools and accesses service capabilities.</p>

<p lang="zh-CN">作者以自己的任务进度面板为例：Agent 原本通过服务向面板提供进度、问题和数据；完成一次迁移后，它建议增加一个展示性能统计的组件。作者称，自己此前没有提出或设计这个组件，并在下一次迭代中把它加入了服务。这个例子来自作者自述，文章没有提供可供独立复核的运行记录；适合借鉴的是先把建议留下，再由维护者判断是否实现。</p>

<p lang="en">The author describes a task progress dashboard as an example. An agent already sent progress, issues, and data to the dashboard through the service; after a migration, it suggested a widget for displaying performance statistics. The author says they had neither proposed nor designed the widget and added it in the next iteration. This is the author’s account, and the post does not provide a run record for independent verification. The transferable idea is to capture suggestions first and let the maintainer decide what to build.</p>
