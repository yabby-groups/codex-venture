---
category: "coding"
summaryEn: "A tool developer reports a 15-session comparison of browser and connector workflows. The results offer a useful test design, with an important difference in setup."
summaryZh: "一位工具开发者报告了 15 次会话的浏览器与连接器比较；结果可用于设计自己的测试，但各组预先获得的信息不同。"
tags: ["ai-agents", "connectors", "token-usage"]
titleEn: "A 15-session test compared agent browser and connector costs"
titleZh: "15 次会话比较：Agent 用浏览器和连接器各花多少 token"
type: "comparisons"
version: "2026-12-16 author-reported test"
verified: "2026-12-17"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-17T16:07:56+08:00"
sources: [{"title": "OpenAI Skydive got us counting tokens. We tested Claude 15 times.", "url": "https://dev.to/ckrockai/openai-skydive-got-us-counting-tokens-we-tested-claude-15-times-k7b"}]
---
<p lang="zh-CN">同一项社媒账户检查，走浏览器还是调用连接器，token 开销可能相差很大。CK Rock AI 的 Chandler Klose 报告说，团队用 15 个全新的 Claude Code 会话比较了三种配置：浏览器方案平均每次消耗 145,035 tokens，直接使用连接器则为 51,638；两组分别有 3/5 和 5/5 的尝试通过全部检查。</p>

<p lang="en">The token cost of the same social account check can differ substantially depending on whether an agent uses a browser or connectors. Chandler Klose of CK Rock AI reports comparing three setups across 15 fresh Claude Code sessions: the browser setup averaged 145,035 tokens per attempt, while direct connectors averaged 51,638. They passed all checks in 3/5 and 5/5 attempts, respectively.</p>

<p lang="zh-CN">任务要求检查 Buffer 和 Metricool 的账户连接，规划五个平台的发布位置、标出 YouTube 重复项，并只在本地副本中修改一个链接。作者称测试期间没有发布内容。第三组在连接器上加了团队自己开发的 Act 技能，平均消耗 53,024 tokens，同样 5/5 通过；相比直接调用，额外清单平均增加了 1,385 tokens。</p>

<p lang="en">The task was to inspect Buffer and Metricool account connections, plan placements across five platforms, flag the YouTube overlap, and change one link in a local copy. The author says nothing was published during the test. A third setup added the team’s own Act skill to connectors: it averaged 53,024 tokens and also passed 5/5, adding an average of 1,385 tokens over direct connector use.</p>

<p lang="zh-CN">这个结果适合用来设计自己的比较，而不能直接当作工具的普遍性能排名：<a href="https://dev.to/ckrockai/openai-skydive-got-us-counting-tokens-we-tested-claude-15-times-k7b">作者说明</a>，连接器两组预先获得了工具名、任务规则和输出格式。若要判断重复任务是否值得配置连接器，可以固定任务和通过条件，分别在独立会话中记录消耗与成功次数，同时注明各组事先拿到的信息。</p>

<p lang="en">Use the result to design your own comparison, not as a general ranking of the tools. <a href="https://dev.to/ckrockai/openai-skydive-got-us-counting-tokens-we-tested-claude-15-times-k7b">The author notes</a> that both connector setups already had the tool names, task rules, and output format. To decide whether connectors are worth configuring for a recurring task, keep the task and pass criteria fixed, record token use and successes in fresh sessions, and note what information each setup received beforehand.</p>
