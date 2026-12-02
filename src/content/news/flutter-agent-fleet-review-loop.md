---
category: "coding"
summaryEn: "David DeRemer reports that 15 parallel streams merged without conflicts in one overnight Flutter build. A review loop that never reached a conclusion consumed nearly 60 percent of the run’s reported subagent tokens."
summaryZh: "据 David DeRemer 复盘，一次 Flutter 夜跑合并了 15 路并行改动，没有发生冲突。迟迟无法收尾的审查循环用掉了该次运行近六成的子 Agent token。"
tags: ["flutter", "coding-agents", "code-review"]
titleEn: "An overnight Flutter build merged cleanly and spent about 10 million tokens in a review loop"
titleZh: "Flutter 夜跑的 15 路改动顺利合并，审查循环用了约 1000 万 token"
type: "stories"
version: "October 23, 2026 run, reported December 1, 2026"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-03T04:01:36+08:00"
sources: [{"title": "How to run a fleet of AI coding agents unattended: roles, protocol, gates, and t", "url": "https://verygood.ventures/blog/building-with-an-agent-fleet"}]
---
<p lang="zh-CN">10 月 23 日晚上，David DeRemer 让一套编码 Agent 从空仓库开始构建 Flutter 3D 项目 The Very Good Realm。他给了系统一份已批准的计划和一套协作规则，约一小时后又补了两条简短指示。据他在 Very Good Ventures 的复盘，系统自行决定使用 161 个 Agent。按他的描述，每个 Agent 都有明确的角色和负责的代码范围，少数 Agent 负责在不同范围之间传递上下文。在这次历时 8 小时 10 分钟的运行中，15 路并行改动合并时没有冲突，打了标签的发布版本通过了全部 20 道流水线检查。<a href="https://verygood.ventures/blog/building-with-an-agent-fleet">原始复盘</a></p>

<p lang="en">On the night of October 23, David DeRemer started a coding-agent workflow in an empty repository to build The Very Good Realm, a 3D Flutter project. He gave it an approved plan and a coordination protocol, then sent two short follow-up prompts about an hour in. In his Very Good Ventures write-up, he says the workflow chose to use 161 agents. Each agent had a defined role and an area of the codebase to own, and a few carried context across those boundaries. In that single run, which took 8 hours and 10 minutes, changes from 15 parallel build streams merged without conflicts, and a tagged release passed all 20 pipeline checks. <a href="https://verygood.ventures/blog/building-with-an-agent-fleet">Original write-up</a></p>

<p lang="zh-CN">据 DeRemer 报告，同一次运行中，始终没能得出结论的审查循环消耗了约 1000 万 token，占 1720 万子 Agent token 的近六成。下次安排类似的夜跑，可以在计划里写明每路任务负责哪些文件、审查满足什么条件才算通过，以及触及轮次或 token 上限时，要把哪些未决问题和对应改动交回人工。</p>

<p lang="en">DeRemer reports that a review loop in the same run never reached a conclusion and used about 10 million tokens, nearly 60 percent of the 17.2 million subagent tokens. For a similar overnight build, specify which files each stream owns, what qualifies as a review pass, and which unresolved findings and related changes go back to a human when the round or token limit is reached.</p>
