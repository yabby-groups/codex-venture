---
category: "agents"
summaryEn: "GitHub describes how its internal analytics agent reviews queries and session logs between requests, then filters lessons before adding them to future context."
summaryZh: "GitHub 介绍内部数据分析 Agent 如何在请求之间整理查询和会话记录，并用三条标准筛选值得保留的经验。"
tags: ["github", "agents", "memory"]
titleEn: "How GitHub’s Qubot Filters Lessons Between Requests"
titleZh: "GitHub 的 Qubot 如何在两次提问之间筛选经验"
editorial: {"score": 66, "tier": "standard", "audience": "core"}
published: "2026-12-23T16:00:56+08:00"
sources: [{"title": "What if your data analytics agent can learn in between requests?", "url": "https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream"}]
---
<p lang="zh-CN">GitHub 的内部数据分析 Agent Qubot 在两次用户请求之间运行两条自动化流程，从日常查询和会话记录中整理可供未来使用的上下文。GitHub 的 Tobias Tschuemperlin 介绍，这些记录里有反复出现的错误和重试；如果每次回答都搜索数月历史，会增加时间和成本。</p>

<p lang="en">GitHub’s internal analytics agent, Qubot, runs two automated loops between user requests to turn everyday queries and session logs into context for future work. GitHub’s Tobias Tschuemperlin writes that the logs contain recurring errors and retries, but searching months of history for every answer would add time and cost.</p>

<p lang="zh-CN">团队为保留下来的经验设了三条标准：能够改善未来行为、适用于一类任务，并且提供 Agent 尚不知道的新信息。这个设计把历史整理移到响应路径之外，也提醒开发者控制记忆的质量：无用上下文仍会消耗 token，并与更有价值的信息争夺空间。文章所述是 GitHub 内部系统的做法，不能据此推断其他 Agent 会获得相同效果。</p>

<p lang="en">The team applies three criteria to the lessons it keeps: they should improve future behavior, generalize across a class of tasks, and add information the agent does not already know. The design moves historical review outside the response path and puts a quality filter on memory: irrelevant context still consumes tokens and competes with more useful information. The account describes GitHub’s internal system; it does not establish the same results for other agents.</p>
