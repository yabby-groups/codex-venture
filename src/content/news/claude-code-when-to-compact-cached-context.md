---
category: "coding"
summaryEn: "Sparkjoy’s author found that the economics of compaction varied with the task and whether the current context was still cached. Both matter when deciding whether to run /compact in a long session."
summaryZh: "sparkjoy 作者的分析显示，压缩何时划算取决于后续任务和原上下文是否仍在缓存中。长会话到了 60%，可以先看这两个条件。"
tags: ["claude-code", "context-compaction", "caching"]
titleEn: "Before compacting Claude Code at 60%, check what the next task still needs"
titleZh: "Claude Code 到了 60% 要压缩吗？先看下一步还用不用旧上下文"
type: "stories"
version: "December 10, 2026 sparkjoy write-up"
verified: "2026-12-13"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-13T16:04:36+08:00"
sources: [{"title": "When should Claude Code compact?", "url": "https://github.com/max-sixty/sparkjoy/blob/main/docs/when-to-compact.md"}]
---
<p lang="zh-CN">状态栏到了 60%，下一步可能还要反复查前面的文件和决策，也可能已经可以转入一个只需要简短交接的新任务。Claude Code 的 <code>/compact</code> 会把当前会话压缩成摘要，给后续对话腾出空间。sparkjoy 作者在 12 月 10 日的文章里报告，在其分析的任务中，划算的压缩时机从远低于 40 万 token 到用满 100 万 token 都有。<a href="https://github.com/max-sixty/sparkjoy/blob/main/docs/when-to-compact.md">sparkjoy 作者的分析</a></p>

<p lang="en">At 60% on the status bar, your next task might still depend on files and decisions from earlier in the session, or it might need only a short handoff. Claude Code’s <code>/compact</code> summarizes the conversation to free up room for later turns. In a December 10 write-up, the author of sparkjoy reports that the most economical point to compact ranged from well below 400,000 tokens to the full one-million-token window, depending on the task. <a href="https://github.com/max-sixty/sparkjoy/blob/main/docs/when-to-compact.md">The sparkjoy analysis</a></p>

<p lang="zh-CN">在这份分析里，只要原上下文还在缓存中，一次压缩约花 1 美元。若必须选一个固定阈值，作者倾向于 40 万 token，这个数字折中了压缩本身的成本、继续读取长上下文的成本，以及保留上下文还能完成多少工作。作者还描述了一种按任务判断的做法，把缓存中的会话临时分叉，仅发一次请求问模型现在是否值得压缩。据作者报告，这次询问只花几美分。</p>

<p lang="en">In the author’s analysis, a compaction cost around $1 as long as the existing context was still cached. If you have to choose a fixed threshold, the author favors 400,000 tokens as a compromise between the cost of compaction, the cost of reading a longer context, and how much work that context still helps complete. The write-up also describes forking the cached conversation for one request to ask the model whether it’s time to compact. The author reports paying a few cents for that request.</p>

<p lang="zh-CN">手动决定时，先看接下来几轮会不会继续依赖早先的输出和决策，再看原上下文是否仍在缓存中。前者决定压缩后可能要重新找回多少细节，后者决定文章里的约 1 美元估算是否适用。这两个条件比单看状态栏更接近你眼前的取舍。</p>

<p lang="en">For a manual decision, look at whether the next few turns still need earlier outputs and decisions, and whether the existing context is still cached. The first tells you how much detail you might have to recover after compaction. The second tells you whether the write-up’s roughly $1 estimate applies.</p>
