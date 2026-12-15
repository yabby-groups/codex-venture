---
category: "coding"
summaryEn: "Skillland says its SKILL.md validator links each rule to its source and marks thresholds chosen by its authors, giving maintainers a way to investigate findings."
summaryZh: "Skillland 称，其 SKILL.md 校验器为规则附上文档依据，并标出作者自行设定的阈值，方便维护者回查发现项。"
tags: ["agent-skills", "skill-md", "skillland"]
titleEn: "Skillland Makes SKILL.md Checks Traceable to Their Sources"
titleZh: "检查 Skill 写得是否清楚，Skillland 把规则依据一并列出来"
type: "insights"
version: "项目 README，2026-12-15 核查"
verified: "2026-12-15"
status: "current"
tested: false
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-15T20:09:04+08:00"
sources: [{"title": "Show HN: An open-source linter for SKILL.md where every rule quotes the docs", "url": "https://github.com/skillland-io/skill-validator"}]
---
<p lang="zh-CN">写好一个 Skill 后，除了检查它能做什么，还可以检查说明是否足够清楚，方便人和智能体判断何时使用。<a href="https://github.com/skillland-io/skill-validator">Skillland 的开源校验器</a>面向遵循 Agent Skills 规范的 SKILL.md 文件夹，项目称它适用于 Claude Code、Codex 和 Cursor 等工具。</p>

<p lang="en">After writing a skill, you can check whether its instructions make clear enough when it should be used. The <a href="https://github.com/skillland-io/skill-validator">open-source Skillland validator</a> targets SKILL.md folders following the Agent Skills specification; the project says it works with tools including Claude Code, Codex, and Cursor.</p>

<p lang="zh-CN">这个项目的设计重点是让检查结果可以回查：README 称，每条规则都会逐字引用其所依据的规范或厂商文档；如果来源没有规定具体数字，规则会在 <code>ourCall</code> 中标出工具作者自行判断的阈值。检查发现后，可以沿引用核对要求，再决定是否修改。项目采用 MIT 许可证；以上是基于项目文档的介绍，编辑部未运行该工具，分数也不能证明 Skill 的实际行为安全或符合预期。</p>

<p lang="en">The design makes findings traceable. According to the README, each rule quotes the specification or vendor guidance it relies on, while a threshold chosen by the tool’s authors is marked in <code>ourCall</code> when the source does not prescribe a number. That gives maintainers a way to check the underlying guidance before deciding what to change. The project is MIT-licensed. This description is based on its documentation; we have not run the tool, and a score cannot establish that a skill behaves safely or as intended.</p>
