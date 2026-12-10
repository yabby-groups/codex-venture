---
category: "coding"
summaryEn: "The Rust SDK’s minimal example exposes one MCP tool for one turn. The app decides which calls are allowed and can route others to a human for approval."
summaryZh: "saddler 的最小示例只给一轮任务开放一个 MCP 工具。应用逐轮指定允许名单，还可以把名单外的调用交给人审批。"
tags: ["rust", "coding-agents", "mcp"]
titleEn: "saddler lets Rust apps choose which tools a coding agent gets each turn"
titleZh: "saddler 让 Rust 应用逐轮决定编程 Agent 能调用哪些工具"
type: "open-source"
version: "Rust 1.100+ on macOS and Linux, per project documentation"
verified: "2026-12-11"
status: "current"
tested: false
project: "697fbd2627fc6a6b8e17782cd4e5c7bd2dba19877c309237a35666b5cb12178d"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-11T04:00:02+08:00"
sources: [{"title": "celestiaorg/saddler", "url": "https://github.com/celestiaorg/saddler"}]
---
<p lang="zh-CN">saddler 的 Rust 示例给编程 Agent 的一轮任务只开放一个应用工具 <code>add</code>。应用通过 MCP 把这个工具提供给 Agent，同时接收统一格式的事件，并把会话记录写到内存里。按项目 README，应用可以逐轮指定允许调用的工具。名单外的调用默认拒绝，也可以配置为征询人工许可。</p>

<p lang="en">In saddler’s Rust example, the coding agent gets one application tool for a single turn: <code>add</code>. The app exposes it through MCP, receives events in a common format, and records the transcript in memory. According to the project README, the app can set an allowlist for each turn. Calls outside the list are denied by default or can be routed to a human for permission.</p>

<p lang="zh-CN">SDK 用统一的 <code>Provider</code> 接口接入 Claude Code、Codex、Cursor 等后端，应用可以保留自己的界面和业务数据存储。对于只想让 Agent 完成一个应用内操作的 Rust 开发者，示例展示了怎样从单个工具开始。文档列出的环境是 macOS 或 Linux，Rust 1.100 及以上。本文依据项目文档，未运行示例。<a href="https://github.com/celestiaorg/saddler">项目与示例</a></p>

<p lang="en">The SDK connects to backends such as Claude Code, Codex, and Cursor through a common <code>Provider</code> interface, so the app can keep its own UI and domain storage. For Rust developers who need an agent to perform one operation inside an app, the example shows how to start with a single tool. The documented requirements are macOS or Linux and Rust 1.100 or later. This write-up draws on the docs, with no hands-on run. <a href="https://github.com/celestiaorg/saddler">Project and examples</a></p>
