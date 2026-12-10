---
category: "coding"
summaryEn: "The design-interview README shows how to record screen states and visual choices, trace each rule back to an answer, and leave those decisions in project files."
summaryZh: "design-interview 的文档给出一种交接方法，把页面状态和视觉选择写进项目文件，并保留每条规则对应的访谈回答。"
tags: ["design-interview", "design-systems", "agent-handoff"]
titleEn: "Give the next coding agent design rules it can trace back to your answers"
titleZh: "给下一轮编码 Agent 留一份能追溯到访谈答案的设计约定"
type: "insights"
version: "README workflow documented on 2026-12-10"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-11T00:03:03+08:00"
sources: [{"title": "Show HN: Design interview, create apps with taste", "url": "https://github.com/Zazai840/design-interview"}]
---
<p lang="zh-CN">把同一个页面交给下一轮编码 Agent 时，最值得留下的是每条设计决定来自哪次回答。Zazai840 在 design-interview 的 README 里把这个要求放进了访谈流程。先问用户要完成哪些任务，再谈视觉偏好、列出页面和各个状态，最后走一遍主要任务。文档里的流程要求设计规则能追溯到回答，并让 AGENTS.md 指向产出的 PRODUCT.md 和 DESIGN.md。</p>

<p lang="en">When a new coding agent picks up a screen, it helps to know which answer led to each design decision. Zazai840 makes that part of the interview format in the design-interview README. The interview starts with what users need to do, covers visual preferences and screen states, and ends with a walkthrough of the main tasks. The documented flow traces design rules back to interview answers and points to the resulting PRODUCT.md and DESIGN.md from AGENTS.md.</p>

<p lang="zh-CN">可以从一个常改的页面开始，把加载、空白和失败时该显示什么问清楚，再把答案写进 DESIGN.md，留给下一轮修改时查阅。Zazai840 用自己的 Mac 听写应用 openstream 举例，称项目曾根据一次访谈生成的 DESIGN.md 重做界面。本文未运行该技能，也未验证后续会话读取或采用规则的情况。<a href="https://github.com/Zazai840/design-interview">design-interview 官方仓库</a></p>

<p lang="en">Try the format on one screen you change often. Spell out what it should show while loading, when it’s empty, and when something fails, then record the answers in DESIGN.md for the next session. Zazai840 cites openstream, their Mac dictation app, as an example and says its screens were rebuilt from a DESIGN.md produced in one interview. We haven’t run the skill or verified whether later sessions read and follow the rules. <a href="https://github.com/Zazai840/design-interview">Official design-interview repository</a></p>
