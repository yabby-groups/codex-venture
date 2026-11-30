---
category: "open-source"
summaryEn: "Regrip turns recorded agent tool calls into regression cases for MCP server upgrades. The replay covers the calls you captured."
summaryZh: "Regrip 把 Agent 实际发过的工具调用变成 MCP 服务器升级时的回归样本，覆盖范围取决于录到了哪些调用。"
tags: ["regrip", "mcp", "regression-testing"]
titleEn: "Regrip replays real agent tool calls before an MCP server upgrade"
titleZh: "升级 MCP 服务器前，Regrip 可以重放 Agent 发过的工具调用"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-11-30T12:16:10+08:00"
sources: [{"title": "Paraspandey-debugs/regrip", "url": "https://github.com/Paraspandey-debugs/regrip"}]
---
<p lang="zh-CN">升级 MCP 服务器前，Regrip 可以把 Agent 实际发过的工具调用拿到新版服务器上重放，作为兼容性回归样本。检查能覆盖哪些调用，取决于之前录到了什么。如果某条关键工作流从未跑进录制样本，这轮重放就检验不到它。</p>

<p lang="en">Before an MCP server upgrade, Regrip can replay tool calls an agent actually made against the new version and use them as regression cases. Coverage depends on what was recorded. A critical workflow that never made it into the recording falls outside that replay.</p>

<p lang="zh-CN">项目 README 用官方 filesystem MCP 服务器从 2025.3.28 升到 2025.11.25 做示例。这两个版本号属于示例中的服务器。本文依据项目文档，未运行示例或确认重放检出了哪些差异。<a href="https://github.com/Paraspandey-debugs/regrip">项目仓库</a></p>

<p lang="en">The project README illustrates the approach with an upgrade of the official filesystem MCP server from 2025.3.28 to 2025.11.25. Those version numbers refer to the server in the example. This coverage is based on the project documentation. We did not run the example or verify what differences the replay detected. <a href="https://github.com/Paraspandey-debugs/regrip">Project repository</a></p>
