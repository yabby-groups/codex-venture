---
category: "coding"
summaryEn: "Swipe-left turns an agent’s proposed code simplifications into small batches of cards, leaving each removal decision with the developer."
summaryZh: "swipe-left 把 Agent 提出的代码简化建议分批做成卡片，让开发者逐项决定是否删除。"
tags: ["coding-agents", "code-review", "developer-tools"]
titleEn: "Review an agent’s code cleanup five cards at a time"
titleZh: "把 Agent 的代码清理建议分成五张卡片，逐项决定去留"
type: "insights"
version: "README accessed 2026-12-16"
verified: "2026-12-16"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-16T12:08:56+08:00"
sources: [{"title": "Show HN: Swipe-left – Tinder for your agent's slop", "url": "https://github.com/meffmadd/skills/blob/swipe-left/skills/swipe-left/README.md"}]
---
<p lang="zh-CN">面对编码 Agent 留下的一长串改动，swipe-left 提议先发五张待审卡片：每张展示一处代码、提出简化的理由，以及预计能省下多少行。开发者可以逐张选择删除或保留，审完再领取下一组；一次左滑本身只记录决定，代码修改要通过用户定义的后续动作触发。</p>

<p lang="en">When a coding agent leaves a long list of changes, swipe-left proposes dealing five review cards at a time. Each card shows a piece of code, the reason for simplifying it, and an estimated line saving. Developers can choose to remove or keep each one before dealing another batch. A left swipe records the decision; a user-defined follow-up action is needed to change code.</p>

<p lang="zh-CN">项目作者 meffmadd 在 <a href="https://github.com/meffmadd/skills/blob/swipe-left/skills/swipe-left/README.md">README</a> 中介绍，swipe-left 借助 simplification-review skill 寻找过度抽象、防御性检查、不必要的重试和回退，以及重复或过度绑定实现细节的测试。界面支持撤销、就卡片向 Agent 提问，并可把卡片交给 Agent 在工作树中修复。这个设计把删除决定留给审阅者：例如，一项防御性检查即使被列为候选，也可以选择保留。</p>

<p lang="en">In the project <a href="https://github.com/meffmadd/skills/blob/swipe-left/skills/swipe-left/README.md">README</a>, author meffmadd says swipe-left uses the simplification-review skill to find excessive abstractions, defensive checks, unnecessary retries and fallbacks, and tests that duplicate one another or pin implementation details. The interface supports undo, questions to the agent about a card, and an action that hands a card to the agent for a worktree fix. The reviewer retains the removal decision: a defensive check flagged for review can still be kept.</p>

<p lang="zh-CN">README 称该工具可配合有 shell 的 Agent 使用，包括 Claude Code 和 Pi；它需要 Node 23.6 或以上，并把记录保存在本地 <code>.swipe-left/</code> 目录。以上是基于项目文档的介绍，尚未运行或核实建议的准确率。</p>

<p lang="en">The README says the tool works with agents that have a shell, including Claude Code and Pi. It requires Node 23.6 or later and stores records locally in <code>.swipe-left/</code>. This account is based on the project documentation; we have not run the tool or verified the accuracy of its suggestions.</p>
