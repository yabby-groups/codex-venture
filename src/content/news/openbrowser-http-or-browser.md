---
category: "agents"
summaryEn: "OpenBrowser’s MCP server can fetch a page without launching a browser, but that route cannot run JavaScript or use browser cookies."
summaryZh: "OpenBrowser 的 MCP 服务可以不启动浏览器抓取网页，但这条路径无法运行 JavaScript 或使用浏览器 Cookie。"
tags: ["openbrowser", "mcp", "web-scraping"]
titleEn: "OpenBrowser can fetch a page without launching a browser"
titleZh: "OpenBrowser 抓取网页时，可以不启动浏览器"
type: "skills"
version: "MCP 2026-07-28"
verified: "2026-12-20"
status: "current"
tested: false
project: "7374bb9026d8a0347957674923166518c3311eadc40ae909519629ccae80572f"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-20T10:00:30+08:00"
sources: [{"title": "setup", "url": "https://github.com/billy-enrizky/openbrowser-ai/blob/main/plugin/skills/setup/SKILL.md"}]
---
<p lang="zh-CN">查一个不依赖脚本的网页时，OpenBrowser 提供了不启动浏览器的路径：其本地 MCP 服务中的 <code>scrape_web</code> 通过 HTTP 获取单个页面，不启动 Chrome、Blink 或 V8。代价也很明确：这条路径拿不到 JavaScript 执行结果、截图或浏览器 Cookie。</p>

<p lang="en">For a page that does not depend on scripts, OpenBrowser offers a route that does not launch a browser. Its local MCP server’s <code>scrape_web</code> tool fetches one page over HTTP without starting Chrome, Blink, or V8. The tradeoff is explicit: this path cannot use JavaScript, capture screenshots, or access browser cookies.</p>

<p lang="zh-CN">按项目的 setup 文档，现代 MCP 协议版本 <code>2026-07-28</code> 的客户端可以使用这个工具；较旧握手版本看到的工具目录不包含它。需要浏览器状态或页面交互时，文档提供 <code>create_context</code> 和 <code>execute_code</code>：前者返回上下文句柄，供有状态调用使用。安装后的本地服务入口是 <code>openbrowser-ai --mcp</code>；这是基于文档的功能介绍，未进行运行测试。</p>

<p lang="en">According to the project’s setup documentation, clients using MCP protocol version <code>2026-07-28</code> can access the tool; catalogs served to older handshake versions do not include it. For browser state or page interaction, the documentation offers <code>create_context</code> and <code>execute_code</code>; the former returns a handle for stateful calls. The installed local server starts with <code>openbrowser-ai --mcp</code>. This description is based on the documentation, not a hands-on test.</p>
