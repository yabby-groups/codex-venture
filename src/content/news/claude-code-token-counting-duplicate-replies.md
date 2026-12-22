---
category: "coding"
summaryEn: "An AmpUp co-founder found that summing usage across Claude Code log lines could count one reply several times. His four-week comparison shows why a fixed correction factor would not suffice."
summaryZh: "AmpUp 联合创始人发现，按 Claude Code 日志行累加用量可能重复计算同一条回复。四周记录的对照说明，不能用固定倍数修正统计。"
tags: ["claude-code", "token-usage", "logs"]
titleEn: "Why a Claude Code reply can be counted more than once"
titleZh: "一条 Claude Code 回复，为何会被计入多次用量"
type: "stories"
version: "2026-12-22 author account"
verified: "2026-12-23"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-23T04:07:00+08:00"
sources: [{"title": "Claude Code said I used 37B tokens. I used 19B", "url": "https://www.ampup.ai/blog/claude-code-token-usage"}]
---
<p lang="zh-CN">AmpUp 联合创始人 Rahul Goel 在制作 Claude Code Wrapped 时发现，自己的四周用量在 Claude Code 的 Stats 页面上显示为 371 亿 token；按他对日志去重后的计数，则是 191 亿。两者的差距来自一次回复在日志中可能占据多行：thinking、文本和工具调用各有记录，而每行都可能带着整条回复的用量。</p>

<p lang="en">While building Claude Code Wrapped, AmpUp co-founder Rahul Goel found that Claude Code’s Stats screen showed 37.1 billion tokens for four weeks of his usage. His deduplicated log count was 19.1 billion. The difference, he reports, arose because one reply could occupy several log lines—for thinking, text and a tool call—with each line carrying the usage for the whole reply.</p>

<p lang="zh-CN">Goel 举例说，如果一条用掉 1,000 token 的回复被拆成三行，直接把各行用量相加就会得到 3,000。拆分行数随回复而异，因此这个案例不能简单地把 Stats 数字除以二；自行分析会话日志时，需要留意是否按回复去重。Goel 还发现，Wrapped 原先的统计包含自动运行，也可能漏掉整月数据，团队随后调整了计数方式。这个发现描述的是用量统计口径，不能据此认定账单有误。</p>

<p lang="en">Goel gives the example of a 1,000-token reply split across three lines: summing the usage on those lines would produce 3,000. Because replies can split into different numbers of lines, dividing a Stats total by two is not a general correction. Developers analyzing session logs should check whether they are deduplicating by reply. Goel also found that Wrapped’s original counts included automated runs and could miss entire months, so the team changed its counting method. The account concerns usage reporting; it does not establish a billing error.</p>
