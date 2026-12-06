---
category: "coding"
summaryEn: "SkillUnit generates agent-facing Markdown from code checks and gives prose guidance a separate test. A default timeout shows where to start."
summaryZh: "SkillUnit 从代码检查生成给 Agent 读的 Markdown，还能用决策题检查文字说明。要试这个思路，可以先挑一个容易过时的默认值。"
tags: ["skillunit", "agent-skills", "testing"]
titleEn: "Can a unit test keep an agent skill’s API defaults current?"
titleZh: "库的默认值改了，Agent 的 Skill 能跟着测试更新吗？"
type: "insights"
version: "Project README reviewed December 5, 2026"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-06T08:04:32+08:00"
sources: [{"title": "Show HN: SkillUnit – build your agent skill from your tests", "url": "https://github.com/Elecash/skillunit"}]
---
<p lang="zh-CN">如果库的默认超时从 30 秒改成 10 秒，单元测试和给编码 Agent 看的 Skill 说明通常都得改。Raúl Jiménez 的 SkillUnit 把可断言的接口行为交给 Proof。按 README 的设计，开发者用现有测试运行器检查默认值、错误携带的数据或接口形状，SkillUnit 据此生成 Markdown 说明。文档列出的运行器包括 Vitest、Jest 和 Node.js 自带的 node:test。<a href="https://github.com/Elecash/skillunit">SkillUnit 项目</a></p>

<p lang="en">If a library changes its default timeout from 30 seconds to 10, both the unit test and the coding agent’s skill may need an update. Raúl Jiménez’s SkillUnit puts checkable API behavior in a layer called Proof. According to the README, you use your existing runner to check defaults, error payloads, or API shapes, and SkillUnit generates Markdown documentation from those checks. Documented runners include Vitest, Jest, and Node.js’s built-in node:test. <a href="https://github.com/Elecash/skillunit">SkillUnit project</a></p>

<p lang="zh-CN">团队约定可以交给另一层 Test。例如，写下「只有幂等请求才可自动重试」，再让决策模型读完 Skill 后判断一个具体请求能不能重试。答案能反映这道题里的文字是否说清了，实际工作中 Agent 会不会照做，需要单独验证。本文依据项目文档，未运行测试。</p>

<p lang="en">A second layer, Test, is for guidance expressed in prose. For example, a skill could say that only idempotent requests should be retried automatically, then ask a decision model whether a sample request qualifies. The answer tells you how the guidance reads in that case. Whether an agent follows it while working calls for a separate check. We reviewed the project documentation without running its tests.</p>
