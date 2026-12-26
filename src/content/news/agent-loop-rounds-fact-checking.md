---
category: "coding"
summaryEn: "A reported laptop experiment pairs fact checklists with timing to show what extra agent research rounds bought—and where the result stops generalizing."
summaryZh: "一项笔记本实验用事实清单和计时比较 Agent 研究轮次，展示额外等待换来了什么，以及这一结果的适用边界。"
tags: ["agents", "evaluation", "local-models"]
titleEn: "How much does another agent research round buy?"
titleZh: "Agent 多研究一轮，值得多等多久？"
type: "workflows"
version: "Gemma 4 E2B; reported experiment published 2026-12-25"
verified: "2026-12-26"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-26T12:06:30+08:00"
sources: [{"title": "How Many Times Should an AI Agent Loop? Run Two Rounds and Stop", "url": "https://dev.to/gde/how-many-times-should-an-ai-agent-loop-run-two-rounds-and-stop-5bb4"}]
---
<p lang="zh-CN">给本地 Agent 多一次研究机会，也要算上等待时间。xbill 报告，在一台笔记本的 CPU 上用 Gemma 4 E2B 生成课程时，第二轮研究平均增加 0.8 个清单事实，第三轮只增加 0.2 个；12 次第三轮运行中有 10 次没有增加新事实。一轮、两轮和三轮课程的中位耗时分别为 145、216 和 325 秒。</p>

<p lang="en">Another research pass gives a local agent another chance to improve, but it also adds time. In xbill’s reported laptop CPU experiment with Gemma 4 E2B, a second research round added an average of 0.8 checklist facts, while a third added 0.2; 10 of 12 third-round runs added none. Median course generation times were 145, 216 and 325 seconds for one, two and three rounds respectively.</p>

<p lang="zh-CN">要为自己的工作流设停止条件，可以先选一组代表性任务，为每项准备可核对的事实清单，再分别运行不同轮数，记录成品覆盖了哪些事实以及耗时。作者用 12 个主题、每个主题 10 个来自维基百科文章的事实检查了 60 门课程。这个计数衡量的是清单覆盖，并不保证课程里的其他内容正确。</p>

<p lang="en">To set a stopping rule for your own workflow, choose representative tasks, prepare a checkable fact list for each, and compare both completed-output coverage and elapsed time at different round limits. The author checked 60 courses against lists of 10 facts for each of 12 topics, drawn from Wikipedia articles. That count measures checklist coverage; it does not establish that everything else in a course is correct.</p>

<p lang="zh-CN">应用中的评审模型也几乎立即放行所有结果，导致循环很少继续。因此，先检查评审器是否真的会退回有缺陷的工作，再决定是否依赖它停止。两轮是这套应用和任务中的观察结果，不是其他 Agent 的通用最佳轮数。</p>

<p lang="en">The app’s judge model also passed almost everything immediately, so the loop rarely continued. Check whether a judge actually sends flawed work back before relying on it to stop a loop. Two rounds are an observation from this app and its tasks, not a universal optimum for other agents.</p>
