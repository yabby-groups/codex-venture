---
category: "coding"
summaryEn: "The CLI scans MCP configuration files for both stdio and Streamable HTTP servers. Proxying is limited to stdio, and drift checks compare tool names and descriptions."
summaryZh: "mcpscope 能扫描 stdio 和 Streamable HTTP 两类 MCP 配置。代理只支持 stdio，工具变动比较只覆盖名称和描述。"
tags: ["mcpscope", "mcp", "cli"]
titleEn: "mcpscope inventories MCP servers across client configs"
titleZh: "换过几个 AI 客户端？mcpscope 帮你盘点 MCP 配置"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-12T20:00:52+08:00"
sources: [{"title": "HLY-0601/mcpscope", "url": "https://github.com/HLY-0601/mcpscope"}]
---
<p lang="zh-CN">换过几个 AI 客户端，想知道这台机器还配置了哪些 MCP 服务器，可以先看 mcpscope 的 <code>scan</code>。MCP 是客户端连接外部工具的协议。项目 README 的示例展示了 <code>scan</code> 如何从配置文件入手，为清理旧条目提供一份清单。</p>

<p lang="en">If you’ve switched AI clients and lost track of which Model Context Protocol (MCP) servers are still configured, mcpscope’s <code>scan</code> gives you a place to start. The project README shows the command scanning configuration files, which can help you take inventory before cleaning up old entries.</p>

<p lang="zh-CN">盘点之后，再看连接方式。README 说 <code>scan</code> 和 <code>doctor</code> 都覆盖通过标准输入输出连接的 stdio，以及 Streamable HTTP。当前 <code>proxy</code> 只支持 stdio。升级服务器后，如果还想确认工具参数是否变了，需要另查参数 schema，也就是参数名称、类型和约束的定义。mcpscope 的变动比较只覆盖工具名和描述。本文依据项目文档，未运行该工具。<a href="https://github.com/HLY-0601/mcpscope">mcpscope 官方仓库</a></p>

<p lang="en">Once you have an inventory, check how each server connects. The README says <code>scan</code> and <code>doctor</code> cover both stdio, which uses standard input and output, and Streamable HTTP. The current <code>proxy</code> supports stdio only. After a server upgrade, check the parameter schema separately if you need to know whether argument names, types, or constraints changed. mcpscope’s drift check compares tool names and descriptions. This account is based on the project documentation. We did not run the tool. <a href="https://github.com/HLY-0601/mcpscope">Official mcpscope repository</a></p>
