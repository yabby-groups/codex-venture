---
category: "agents"
summaryEn: "JaXon Agents documents a handoff rule for coding teams that use agents. Send interface conflicts back to the planner and implementation findings back to the coder."
summaryZh: "JaXon Agents 的协作示例给评审意见划出两条去路：接口约定冲突退回方案负责人，实现偏差退回编码者。"
tags: ["coding-agents", "code-review", "collaboration"]
titleEn: "When an interface conflicts with the plan, JaXon’s coder stops and posts the blocker"
titleZh: "接口和方案对不上时，JaXon 的编码 Agent 先停工，把卡点贴到看板"
type: "open-source"
version: "README dev-loop example reviewed 2026-11-30"
verified: "2026-11-30"
status: "current"
tested: false
project: "6a4b74dcf14845e4e1b941f5f7e837504ad6c63a569836b3b711848af35cb070"
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-11-30T10:04:47+08:00"
sources: [{"title": "RickoNoNo3/jaxon-agents", "url": "https://github.com/RickoNoNo3/jaxon-agents"}]
---
<p lang="zh-CN">JaXon Agents 的 dev-loop 示例给编码 Agent 设了一个停工条件。如果现有代码和方案约定的接口对不上，coder 就在自己的看板上写明卡点，等 planner 修改方案。coder 可以按方案实现，修改方案的权限留给 planner。<a href="https://github.com/RickoNoNo3/jaxon-agents">JaXon Agents 项目仓库</a></p>

<p lang="en">The JaXon Agents dev-loop example gives the coding agent a clear reason to stop. If the interface in the plan conflicts with the existing code, the coder posts the blocker on its board and waits for the planner to revise the plan. The coder implements the plan, and the planner owns changes to it. <a href="https://github.com/RickoNoNo3/jaxon-agents">JaXon Agents repository</a></p>

<p lang="zh-CN">项目 README 还给 reviewer 安排了只读评审，并把意见按设计和实现分流。可以把这条交接规则用到自己的流程里：接口约定本身有冲突，就退回 planner，说明哪两处对不上。实现偏离了已定方案，就退回 coder，指出偏离的位置。这是项目文档描述的角色分工，实际执行效果仍待验证。</p>

<p lang="en">The project README also describes a read-only reviewer and routes findings by whether they concern design or implementation. The same handoff rule can work in your own workflow. Send a conflicting interface contract to the planner with both sides of the mismatch. Send an implementation that departs from the agreed plan back to the coder with the location of the divergence. The project documents this division of responsibilities, and its effectiveness in practice remains unverified.</p>
