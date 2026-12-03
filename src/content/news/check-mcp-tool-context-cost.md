---
category: "agents"
summaryEn: "One survey counted 10,461 tokens in a single MCP tool definition. Check how your client loads tools, then compare input usage with a smaller set that still covers your task."
summaryZh: "一项调查估算，单个 MCP 工具定义就有 10,461 token。先确认客户端何时加载工具，再用一组够用的精简配置对照输入用量。"
tags: ["mcp", "tool-definitions", "context"]
titleEn: "One MCP tool definition took 10,461 tokens. How much does your client send?"
titleZh: "一个 MCP 工具定义就有 10,461 token，你的客户端会发多少？"
blocks: [{"kind": "notice", "text": {"en": "Check that both runs can use the tools the task requires. A lower input-token count is only comparable if the task can still be completed.", "zh": "确认两次运行都能使用任务必需的工具。如果缩减配置后任务做不完，两次输入 token 的差值就不能直接当作节省量。"}, "title": {"en": "Keep the task runnable", "zh": "对照时保留任务必需的工具"}}]
type: "workflows"
version: "December 1, 2026 MCP survey. Actual usage depends on the client and configuration."
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-12-03T08:00:35+08:00"
sources: [{"title": "What 78 popular MCP servers send to the model on every request", "url": "https://dev.to/simplymanas/what-78-popular-mcp-servers-send-to-the-model-on-every-request-1mba"}]
---
<p lang="zh-CN">一个用于移动或重命名 OneDrive 项目的 MCP 工具，光是定义就被 Manas Ranjan Dash 估算为 10,461 token。它来自 Softeria 的社区版 Microsoft 365 MCP 服务。在 Dash 12 月 1 日的调查中，78 个成功启动并列出工具的服务共提供 2,267 个工具，单个服务的工具定义长度中位数为 3,522 token。工具定义包含名称、描述和输入参数结构，模型靠这些信息选择工具并构造调用。<a href="https://dev.to/simplymanas/what-78-popular-mcp-servers-send-to-the-model-on-every-request-1mba">Dash 的调查</a></p>

<p lang="en">Manas Ranjan Dash estimated that a single MCP tool for moving or renaming a OneDrive item takes 10,461 tokens to describe. The tool comes from Softeria’s community Microsoft 365 MCP server. In Dash’s December 1 survey, 78 servers started and listed 2,267 tools, with a median of 3,522 tokens in tool definitions per server. A definition gives the model the tool’s name, description, and input schema so it can choose the tool and form a call. <a href="https://dev.to/simplymanas/what-78-popular-mcp-servers-send-to-the-model-on-every-request-1mba">Dash’s survey</a></p>

<p lang="zh-CN">排查自己的客户端时，先确认它是把完整工具列表随请求发给模型，还是按需加载。挑一个常做的任务，列出完成它所需的工具，再看客户端能否按工作区关闭整个服务，或只启用服务中的部分工具。若能调整，就用同一模型和提示词各开一个新会话，分别测试当前配置和缩减后的配置。</p>

<p lang="en">Start by checking whether your client sends the full tool list with each request or loads tools on demand. Pick a task you run often, list the tools it requires, and check whether your client can disable a server for a workspace or enable only selected tools. If it offers either control, use the same model and prompt in two fresh sessions to compare your current setup with the smaller one.</p>

<p lang="zh-CN">客户端若提供请求级用量，先对照首个模型请求的输入 token，再核对完整任务的用量。首个请求能减少工具返回内容和后续对话带来的干扰。调查数字适合帮你挑出先查哪个服务，实际 token 和费用以客户端或服务商的用量记录为准。</p>

<p lang="en">If your client shows per-request usage, compare input tokens on the first model request, then check usage for the full task. Starting with the first request reduces interference from later conversation and tool outputs. Use the survey to decide which server to inspect first. For actual token usage and charges, check your client or provider’s records.</p>
