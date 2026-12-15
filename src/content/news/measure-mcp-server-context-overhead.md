---
category: "coding"
summaryEn: "A controlled measurement of one MCP server shows how tool search changes its first-request prompt overhead, and offers a comparison method for your own setup."
summaryZh: "一组针对单个 MCP 服务的对照测量，展示工具搜索如何改变首次请求的提示词开销，也提供了检查自身配置的思路。"
tags: ["mcp", "claude-code", "context", "tool-search"]
titleEn: "How much context does an idle MCP server use?"
titleZh: "MCP 服务还没被调用，会占多少上下文？"
type: "comparisons"
version: "Claude Code 2.1.288; DPOLens; first model request"
verified: "2026-12-15"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-15T20:06:10+08:00"
sources: [{"title": "How many tokens does an MCP server add to every request? I measured it", "url": "https://dev.to/alkhatibdev/how-many-tokens-does-an-mcp-server-add-to-every-request-i-measured-it-2hmo"}]
---
<p lang="zh-CN">一个 MCP 服务即使没有被调用，也可能占用编码助手的上下文。Alkhatib Adam 测量了自己的 DPOLens 服务：在 Claude Code 2.1.288 的首次模型请求中，开启工具搜索时，服务带来的提示词增量中位数为 604 tokens；关闭工具搜索时为 2,878。工具搜索会让工具描述等到模型查找工具时才进入提示词。</p>

<p lang="en">An MCP server can take up context even when the coding assistant never calls it. Alkhatib Adam measured his DPOLens server in the first model request from Claude Code 2.1.288: the median prompt increase was 604 tokens with tool search enabled and 2,878 with it disabled. Tool search defers a tool’s description until the model looks it up.</p>

<p lang="zh-CN">这组对照提供了一种检查自己配置的思路：对同一批任务分别记录不接入服务、接入完整服务，以及移除服务指令后的首次请求；再分别比较工具搜索开启和关闭的结果。作者使用 Claude Sonnet 5.5，让 30 个任务各运行一次，合计新输入、写入提示词缓存和从缓存读取的 token，并取中位数。移除指令的对照有助于区分服务指令与其他开销。</p>

<p lang="en">The comparison suggests a way to inspect your own setup: record the first request for the same set of tasks without the server, with the full server, and with its instructions removed; then compare results with tool search on and off. The author ran 30 tasks once each with Claude Sonnet 5.5, summed new input tokens and tokens written to and read from the prompt cache, and reported medians. Removing the instructions helps separate their contribution from other overhead.</p>

<p lang="zh-CN">这些数字只覆盖一个服务、一个配置和每个任务的首次请求，不能直接推算其他 MCP 服务的占用或费用。后续请求是否查找工具，以及缓存计费方式，都会影响实际结果。<a href="https://dev.to/alkhatibdev/how-many-tokens-does-an-mcp-server-add-to-every-request-i-measured-it-2hmo">作者的原始测量</a>列出了各组数据。</p>

<p lang="en">These figures cover one server, one configuration and the first request for each task; they do not directly predict context use or cost for other MCP servers. Whether later requests look up tools, and how cached tokens are billed, will affect the result. The <a href="https://dev.to/alkhatibdev/how-many-tokens-does-an-mcp-server-add-to-every-request-i-measured-it-2hmo">author’s original measurement</a> lists the comparison figures.</p>
