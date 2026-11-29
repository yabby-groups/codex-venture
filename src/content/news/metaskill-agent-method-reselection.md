---
category: "agents"
summaryEn: "MetaSkill organizes existing skills under reusable methods. The authors’ benchmark comparisons separate the effect of guiding skill calls from the added benefit of switching methods mid-task."
summaryZh: "MetaSkill 用可复用的解题方法组织已有技能。作者通过基准对照拆开了两种收益：用方法引导技能调用，以及在任务中途重选方法。"
tags: ["metaskill", "agent-skills", "orchestration"]
titleEn: "MetaSkill lets agents switch methods mid-task"
titleZh: "MetaSkill 让 Agent 卡住时能换一种解题方法"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-11-29T19:03:19+08:00"
sources: [{"title": "MetaSkill: Reusable Problem-Solving Methods for Adaptive Skill Orchestration in LLM Agents", "url": "https://arxiv.org/abs/2611.29274"}]
---
<p lang="zh-CN">MetaSkill 把「怎么解题」放在技能调用之上。论文作者设计了两层框架：方法层从 26 种预先选定的方法中挑一种，把方法中的抽象角色对应到当前任务对象。执行层再据此确定中间目标、协调 Agent 已有的技能，并在遇到问题时尝试修复或重选方法。</p>

<p lang="en">MetaSkill puts a layer for choosing how to solve a problem above individual skill calls. The paper’s authors designed a two-layer framework. The method layer selects from 26 curated methods and maps abstract roles to objects in the current task. The execution layer uses that plan to set intermediate goals, coordinate the agent’s existing skills, and attempt a repair or select a new method when it runs into trouble.</p>

<p lang="zh-CN">作者在 89 个 SkillsBench 任务和 995 个 ToolHop 样例上评估了这套框架，报告六种配置均优于各自比较的基线。消融结果显示，显式用方法来组织技能调用优于直接提供方法，允许重选还能进一步改善结果。团队可以用同一套技能做类似的对照，看看失败后的表现有多少来自调用流程，有多少来自换法。论文报告的收益限于所评测的任务和配置。</p>

<p lang="en">The authors evaluated the framework on 89 SkillsBench tasks and 995 ToolHop examples and report that it beat the baselines in all six tested configurations. Their ablations favor explicitly using a method to coordinate skills over simply supplying the method, with further gains when reselection is allowed. Teams can make a similar comparison with the same set of skills to see how much recovery depends on orchestration and how much comes from switching methods. The reported gains apply to the tasks and configurations evaluated in the paper.</p>
