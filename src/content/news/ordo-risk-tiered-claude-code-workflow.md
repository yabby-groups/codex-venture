---
category: "coding"
summaryEn: "Ordo’s documented Claude Code workflow handles typos directly, adds tests and review for behavioral changes, and asks for approval on risky plans."
summaryZh: "Ordo 为 Claude Code 设计了三级改动流程：拼写错误直接改，行为变化先测试，高风险计划则等待人工批准。"
tags: ["claude-code", "ordo", "workflow"]
titleEn: "Ordo gives Claude Code a different review process for each risk level"
titleZh: "让 Claude Code 按风险分流：拼写直接改，高风险计划等人批准"
type: "insights"
version: "README verified 2027-01-02"
verified: "2027-01-02"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2027-01-02T08:19:02+08:00"
sources: [{"title": "Show HN: Ordo Claude Code development workflow plugin", "url": "https://github.com/gfarkas-ep/ordo"}]
---
<p lang="zh-CN">改一个拼写错误，和修改数据库，不一定需要走同一套审查流程。Ordo 的 README 描述了一种给 Claude Code 分配工作的方法：先判断改动风险，再决定直接修改，还是加入测试、审查与人工批准。</p>

<p lang="en">Fixing a typo and changing a database do not necessarily need the same review process. Ordo’s README describes a way to give Claude Code different amounts of work: assess the risk of a change first, then decide whether to edit directly or add tests, reviews, and human approval.</p>

<p lang="zh-CN">项目文档将无行为变化的修改列为第 0 级，直接完成；行为变化列为第 1 级，先写测试再进行代码审查；风险高或难以撤销的改动列为第 2 级，需要规格、由独立代理审查的计划和用户批准，之后才进入测试、代码审查、QA 与验收。自动审查最多进行三轮，之后回到用户手中。</p>

<p lang="en">The project documentation assigns changes with no behavioral effect to tier 0 for direct completion. Tier 1 covers behavioral changes and calls for tests first, followed by code review. Tier 2 covers risky or hard-to-reverse changes: a specification and a plan reviewed by separate agents must receive user approval before tests, code review, QA, and acceptance. Automated review is capped at three rounds before returning to the user.</p>

<p lang="zh-CN">这是对<a href="https://github.com/gfarkas-ep/ordo">项目文档</a>的阅读，并非本站实测。README 还记录了一次小型 Python 项目的运行示例；作者明确指出，单次结果不能保证其他任务的成本或耗时。对于想减少低风险修改流程负担的开发者，值得先讨论的具体选择是：哪些改动可以直接完成，哪些必须等人批准。</p>

<p lang="en">This is a reading of the <a href="https://github.com/gfarkas-ep/ordo">project documentation</a>, not a hands-on test by our editors. The README also records one run on a small Python project; its author cautions that a single run cannot guarantee the cost or duration of other tasks. For developers looking to reduce process around low-risk edits, the concrete question is which changes can proceed directly and which should wait for a person’s approval.</p>
