---
category: "open-source"
summaryEn: "The project records agent calls and replays frozen tool results to help locate the first divergence, with a documented concurrency caveat."
summaryZh: "项目通过录制调用和冻结工具结果来定位首次轨迹分叉，但并发相同调用有明确的匹配限制。"
tags: ["ai-agents", "testing", "mcp"]
titleEn: "Find an agent’s first divergent call with agent-forkpoint"
titleZh: "Agent 结果变了？先找第一次走岔的调用"
type: "open-source"
version: "README verified 2027-01-01"
verified: "2027-01-01"
status: "current"
tested: false
project: "6d45a42abd0da8cf302f3afd095aa5f18130a689f1b23e9db1cdb2a5e24c50d8"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2027-01-01T14:00:26+08:00"
sources: [{"title": "guanyy07/agent-forkpoint", "url": "https://github.com/guanyy07/agent-forkpoint"}]
---
<p lang="zh-CN">改了提示词或模型后，agent 的最终结果变了，排查可以从第一次走岔的调用开始。<a href="https://github.com/guanyy07/agent-forkpoint">agent-forkpoint</a> 的 README 描述了一种做法：录制大语言模型和 MCP 工具调用，在固定工具结果的条件下回放，并把轨迹首次分叉用于持续集成检查。</p>

<p lang="en">When an agent produces a different result after a prompt or model change, the first divergent call can be a useful place to investigate. The <a href="https://github.com/guanyy07/agent-forkpoint">agent-forkpoint</a> README describes recording large language model and MCP tool calls, replaying with frozen tool results, and using the first trajectory fork as a continuous integration gate.</p>

<p lang="zh-CN">项目也列出一个并发限制：相同调用没有 callId 时，会按开始顺序匹配；如果两个分支的启动顺序互换，就可能匹配错。项目采用 MIT 许可证；以上依据文档整理，尚未经实际运行验证。</p>

<p lang="en">The project also documents a concurrency limitation: identical calls without a callId are matched by start order, so swapping the initiation order of two branches can produce incorrect matches. The project is MIT-licensed. This account is based on its documentation, not an execution test.</p>
