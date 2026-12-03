---
category: "agents"
summaryEn: "Crossagent keeps models’ first drafts separate until critique. You can try the same sequence by hand on a design decision you already face."
summaryZh: "Crossagent 让不同供应商的模型各自出稿，直到互评才公开方案。手头有个待定的设计问题，就能先手动试一轮。"
tags: ["multi-model", "design-review", "agents"]
titleEn: "Ask two models for a design before showing them each other’s work"
titleZh: "让两个模型各写一份方案，再交换点评"
type: "insights"
version: "README reviewed 2026-12-03"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-03T12:06:39+08:00"
sources: [{"title": "Show HN: Crossagent – brainstorm and cross-check work with multiple LLMs", "url": "https://github.com/gabi200/crossagent"}]
---
<p lang="zh-CN">给同一个设计问题找第二意见时，可以等两份初稿都交齐，再让模型看到对方的方案。gabi2003 的 Crossagent 在 README 里把脑暴和互评分成两轮。第一轮，各家模型分别提出想法。到了互评轮，它们才看到彼此的方案。这给第二个模型留出了机会，让它先写下自己的判断和假设。</p>

<p lang="en">When you want a second opinion on a design, collect both drafts before either model sees the other’s answer. The README for gabi2003’s Crossagent describes two rounds. Models from different providers propose ideas separately, then see one another’s drafts in the critique round. That gives the second model room to put its own reasoning and assumptions on the page first.</p>

<p lang="zh-CN">可以挑一个正在讨论的决定，比如后台任务是否需要单独的队列。在两个新会话里给出相同的约束，让模型各交一份方案，写出所依赖的假设和最可能出问题的地方。两份都到手后再交换，请各自指出对方方案在哪个条件下会失效。要把这套顺序交给 Crossagent 编排，README 列出的前提包括 Node.js 20 或更新版本。跨供应商互评还需要至少两家供应商各有一个受支持、已登录的命令行工具。README 说明了流程，实际评审能否因此改善仍待对照验证。<a href="https://github.com/gabi200/crossagent">Crossagent 项目与 README</a></p>

<p lang="en">Try it on a decision you’re already discussing, such as whether background jobs need their own queue. Give two fresh sessions the same constraints and ask each for a proposal, its assumptions, and the most likely failure case. Once both drafts are in, swap them and ask each model to name a condition under which the other plan would fail. To have Crossagent coordinate those rounds, the README lists Node.js 20 or later as a requirement. Cross-provider critique also needs a supported, signed-in CLI from each of at least two providers. The README documents the sequence. Whether it improves reviews remains untested in the supplied material. <a href="https://github.com/gabi200/crossagent">Crossagent project and README</a></p>
