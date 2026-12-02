---
category: "coding"
summaryEn: "TokenOps ranks Claude Code turns from local session logs. Its sample report shows how to spot a possible cache expiry after a break and interpret dollar estimates based on API list prices."
summaryZh: "TokenOps 从本机会话日志里找出 Claude Code 的高用量轮次。样例报告展示了怎样排查离开太久导致的缓存过期，以及怎样理解按 API 标价估算的费用。"
tags: ["claude-code", "tokenops", "usage"]
titleEn: "Which Claude Code turn used up your allowance? Check the first one back"
titleZh: "Claude Code 一回来就撞额度？先查恢复会话的第一轮"
type: "insights"
version: "Claude Code integration README, 2026-12-02"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-03T00:02:26+08:00"
sources: [{"title": "Show HN: Which prompts ate your Claude Code limit? A local, read-only doctor", "url": "https://github.com/theagentplane/tokenops/tree/main/integrations/claude-code"}]
---
<p lang="zh-CN">如果接着聊了一轮，Claude Code 的用量就突然跳高，先看那一轮离上次发消息隔了多久。TokenOps 的 Claude Code 集成提供 <code>/tokenops:doctor</code>，在本机只读分析会话日志，列出用量最高的提示轮次。项目 README 的样例中，有一轮发生在离开 4 小时 45 分钟后。报告给它标上缓存过期，并把这轮的高用量归因于重新处理旧会话内容。缓存有效时，先前处理过的上下文可以复用。</p>

<p lang="en">If Claude Code usage jumps on the first turn back, check how long it had been since your last message. The TokenOps integration for Claude Code provides <code>/tokenops:doctor</code>, a read-only command that analyzes local session logs and ranks prompts by usage. In the project’s README example, one expensive turn came after a break of four hours and 45 minutes. The report flags an expired cache and attributes the spike to processing earlier conversation context again. A live cache lets the service reuse context it has already processed.</p>

<p lang="zh-CN">读报告时，先找高用量轮次，再对照时间和缓存标记。如果这些轮次反复出现在长时间离开之后，可以试试离开前用 <code>/compact</code> 压缩会话，下次回来再对照首轮用量。报告里的美元金额按 API 标价估算，解读订阅账单时请以实际收费为准。样例中的节省比例也是项目估算。本文依据文档样例，未运行诊断。<a href="https://github.com/theagentplane/tokenops/tree/main/integrations/claude-code">TokenOps 集成文档</a></p>

<p lang="en">Start with the highest-usage turns, then check their timestamps and cache flags. If those turns regularly follow long breaks, try shortening the conversation with <code>/compact</code> before stepping away and compare usage on the next turn back. The dollar figures use API list prices, so consult your actual charges for subscription billing. The savings shown in the example are estimates from the project. This walkthrough uses the documented example. We did not run the diagnostic. <a href="https://github.com/theagentplane/tokenops/tree/main/integrations/claude-code">TokenOps integration documentation</a></p>
