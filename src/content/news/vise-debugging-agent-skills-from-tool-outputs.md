---
category: "agents"
summaryEn: "The VISE preprint uses source code and execution traces to revise agent skills. For maintainers, it suggests a concrete debugging check: verify which output field the next step is supposed to read."
summaryZh: "VISE 预印本用工具源码和执行轨迹修订 Agent 技能。维护者可以借用其中一个排错动作，核对下一步究竟该读哪个输出字段。"
tags: ["agent-skills", "debugging", "benchmarks"]
titleEn: "Skill stuck on step two? Check what step one returned"
titleZh: "Skill 卡在第二步？先查第一步返回了什么"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-11-29T06:02:29+08:00"
sources: [{"title": "VISE: Verifier-Independent Skill Self-Evolution with Feedback from Tool Implementations", "url": "https://arxiv.org/abs/2611.32480"}]
---
<p lang="zh-CN">如果一个 Skill 总在第二步卡住，先看第一步在那次执行中实际返回了什么。11 月 25 日公布的 VISE 预印本把工具源码和执行轨迹一起用于修订 SKILL.md。这个方法从实现中提取输入要求、适用条件和输出格式，再结合任务请求与执行轨迹，找出工作流里漏写或互相冲突的指令。论文摘要提到的一个案例，就把前一步的工具输出接到了后续步骤。</p>

<p lang="en">If a skill keeps getting stuck on step two, check what step one actually returned on the failed run. The VISE preprint, announced November 25, uses tool source code and execution traces together to revise SKILL.md. The method extracts input requirements, usage conditions, and output formats from the implementation, then checks them against the task request and trace to spot missing or conflicting instructions. In one case described in the abstract, the revision connected a tool’s output to a later step.</p>

<p lang="zh-CN">维护自己的 Skill 时，可以拿一次失败记录核对三件事：脚本接收什么输入、在这次执行满足的条件下会返回什么、下一步应该读哪个字段。确认断点之后，把对应条件和字段写进那一步的指令。作者在 SkillsBench 和 SkillLearnBench 上将 VISE 加入四种技能修订方法，报告各方法的平均任务成功率比对应的无验证器基线高 9.14 至 13.35 个百分点。这一范围来自论文的基准评估。<a href="https://arxiv.org/abs/2611.32480">VISE 预印本</a></p>

<p lang="en">For your own skill, take one failed run and check three things: what input the script accepts, what it returns under the conditions in that run, and which field the next step should read. Once you locate the break, put the relevant condition and field in the instruction for that step. The authors added VISE to four skill revision methods on SkillsBench and SkillLearnBench and report gains of 9.14 to 13.35 percentage points in average task success over the corresponding no-verifier baselines. That range comes from the paper’s benchmark evaluation. <a href="https://arxiv.org/abs/2611.32480">VISE preprint</a></p>
