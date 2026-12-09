---
category: "coding"
summaryEn: "Jereme Evans’s repository practice helps decide where a recurring review comment belongs. Put conventions the agent needs up front in repository instructions, and put mechanically checkable rules in checks that explain how to fix failures."
summaryZh: "Jereme Evans 用一套仓库做法处理反复出现的审查意见。动手前要知道的约定写进仓库指令，能自动判断的规则交给会说明修法的检查。"
tags: ["coding-agents", "agents-md", "code-review"]
titleEn: "When a coding agent repeats a mistake, put the fix in the failure message"
titleZh: "编码 Agent 反复犯同一个错？把修法写进失败提示"
type: "insights"
version: "December 8, 2026 author account"
verified: "2026-12-09"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-09T20:04:19+08:00"
sources: [{"title": "Harness engineering patterns for building with AI coding tools", "url": "https://www.jereme.net/writings/harness-engineering-patterns"}]
---
<p lang="zh-CN">同一个编码错误在新会话里又出现时，Jereme Evans 会把修法留在仓库里。他在 2026 年 12 月 8 日发表的文章中写道，有的约定适合放进 AGENTS.md，让编码工具动手前就能读到。有的约束可以写成契约或测试，让工具改完代码后自己检查。</p>

<p lang="en">When a coding tool repeats the same mistake in a fresh session, Jereme Evans puts the fix in the repository. In his December 8, 2026 article, he describes putting conventions in AGENTS.md so the tool can read them before editing, and encoding other constraints in contracts or tests that can check the work afterward.</p>

<p lang="zh-CN">下次准备在代码审查里再贴一遍同样的意见时，可以先看这条规则能否自动检查。如果可以，就让失败提示指出哪条规则没满足，以及下一步该怎么改。Evans 描述的是自己的工作方法，目的是让工具有机会自行修正，少等一次人工反馈。<a href="https://www.jereme.net/writings/harness-engineering-patterns">Jereme Evans 的原文</a></p>

<p lang="en">The next time you’re about to paste the same code review comment, check whether the rule can be enforced automatically. If it can, have the failure message name the rule that was broken and tell the tool what to change next. Evans describes this as a working habit that gives the tool a chance to recover before someone has to step in. <a href="https://www.jereme.net/writings/harness-engineering-patterns">Jereme Evans’s original article</a></p>
