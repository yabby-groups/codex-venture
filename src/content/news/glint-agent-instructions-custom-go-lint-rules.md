---
category: "coding"
summaryEn: "Glint’s author suggests having a coding agent turn recurring project conventions into candidate Go lint rules, then check migration differences and timing."
summaryZh: "Glint 作者建议让编码代理从项目历史和指令中寻找可自动检查的约定，再评估迁移差异与耗时。"
tags: ["go", "linting", "coding-agents"]
titleEn: "Turn recurring agent instructions into candidate Go lint rules"
titleZh: "让代理从项目叮嘱中找出值得自动检查的 Go 规则"
type: "insights"
version: "Glint v1.0.0"
verified: "2026-12-29"
status: "current"
tested: false
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-29T04:04:08+08:00"
sources: [{"title": "Show HN: Glint is faster and more extensible than golangci-lint", "url": "https://lukasschwab.me/glint"}]
---
<p lang="zh-CN">如果编码代理总违反同一条 Go 项目约定，可以先让它查看 Git 历史和 AGENTS.md，找出适合变成自动检查的规则。Glint 作者 Lukas Schwab 在介绍 v1.0.0 时给出了这样的提示词：让代理提出最多三条有价值的自定义分析规则，并解释如何把它们纳入 Glint。</p>

<p lang="en">When a coding agent repeatedly breaks the same Go project convention, one option is to ask it to inspect Git history and AGENTS.md for rules that could become automatic checks. Introducing Glint v1.0.0, author Lukas Schwab published a prompt asking an agent to propose up to three useful custom analysis rules and explain how to incorporate them into Glint.</p>

<p lang="zh-CN">Glint 用 Go 定义 lint 配置，并提供 golangci 兼容辅助。作者的提示词还要求代理在迁移配置时处理规则差异，并多次交错修改文件、运行检查，以评估热缓存下的耗时。作者报告了热缓存下的速度优势，但实际结果取决于项目和所用分析器；这些是基于<a href="https://lukasschwab.me/glint">作者介绍</a>的资料发现，本站未运行测试。</p>

<p lang="en">Glint defines lint configuration in Go and provides golangci compatibility helpers. Schwab’s prompt also asks the agent to resolve rule differences during migration and repeatedly interleave file changes with lint runs to assess warm-cache timing. The author reports a warm-cache speed advantage, but results depend on the project and analyzers. This is a reading of the <a href="https://lukasschwab.me/glint">author’s account</a>; we have not run the tests.</p>
