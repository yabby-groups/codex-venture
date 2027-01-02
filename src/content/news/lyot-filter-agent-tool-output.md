---
category: "open-source"
summaryEn: "Lyot's README describes a local filter for structured command output and a way to inspect token costs by field before an agent reads it."
summaryZh: "Lyot 的 README 介绍了一种本地筛选结构化命令输出的方法，可在 Agent 读取前查看各字段的 token 成本。"
tags: ["coding-agents", "developer-tools", "json"]
titleEn: "Lyot shows which fields consume tokens before an agent reads them"
titleZh: "Lyot 让编码 Agent 读取结果前，先看哪些字段消耗 token"
type: "open-source"
version: "README verified 2027-01-02"
verified: "2027-01-02"
status: "current"
tested: false
project: "4641eb7b95bfb3641520d20b326e044e52badcb633e9d33623095cae0dd3298e"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2027-01-02T22:00:26+08:00"
sources: [{"title": "AgentOSS-org/lyot", "url": "https://github.com/AgentOSS-org/lyot"}]
---
<p lang="zh-CN">大型 API 响应送进编码 Agent 之前，<a href="https://github.com/AgentOSS-org/lyot">Lyot</a> 可以先在本机筛选结构化结果。项目 README 称，开发者可以把命令输出传给 <code>lyot try</code>，查看哪些字段消耗的 token 最多，再判断哪些内容值得保留。</p>

<p lang="en">Before sending a large API response to a coding agent, <a href="https://github.com/AgentOSS-org/lyot">Lyot</a> can filter structured results locally. Its README says developers can pipe command output into <code>lyot try</code> to see which fields consume the most tokens and decide what to retain.</p>

<p lang="zh-CN">README 列出的格式包括 JSON、JSONL、YAML、XML、TOML、CSV 和 TSV，并提供 Agent 连接文档。筛选会影响 Agent 能看到的信息，因此字段取舍需要结合任务判断；现有资料没有说明 token 计数支持的模型，也不足以确认关键字段缺失时的行为。这里依据项目文档介绍，未进行运行测试。</p>

<p lang="en">The README lists JSON, JSONL, YAML, XML, TOML, CSV and TSV among the supported formats and links to documentation for connecting agents. Filtering changes what an agent can see, so field selection depends on the task. The available material does not establish which models the token counting supports or what happens when a critical field is missing. This description is based on the project documentation; we did not run the tool.</p>
