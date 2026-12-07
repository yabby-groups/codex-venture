---
category: "agents"
summaryEn: "FinSkillBench separates the effects of executable tools and procedural documents, giving financial agent teams a way to prioritize work by the failures they see."
summaryZh: "FinSkillBench 拆开评估计算工具和流程文档的作用。金融 Agent 团队可以从最常出错的步骤入手，决定先做哪一项。"
tags: ["finskillbench", "financial-agents", "evaluation"]
titleEn: "Should your financial agent get a calculation tool or a procedure first?"
titleZh: "给金融 Agent 加 Skill，先封装计算函数还是先写流程？"
type: "insights"
version: "arXiv:2610.03564, submitted 2026-10-02"
verified: "2026-12-07"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "vertical"}
published: "2026-12-07T12:04:48+08:00"
sources: [{"title": "Decomposing the Skill Premium in Verifiable Financial Agent Workflows", "url": "https://arxiv.org/abs/2610.03564"}]
---
<p lang="zh-CN">如果金融 Agent 总在组合计算里算错，可以先把那个步骤封装成可验证的函数。如果它算得对，却漏掉风险报告的必填字段，就先写清流程和输出格式。这两类故障正对应 FinSkillBench 预印本里观察到的差异。Jermyn Zhen Yong Bek、Zhuang Qiang Bok 和 Zhongtian Sun 报告，可执行工具在计算密集的工作流中贡献更大，流程或输出结构卡住时，文档更有用。需要解释判断的任务则能同时受益于两者。<a href="https://arxiv.org/abs/2610.03564">FinSkillBench 预印本</a></p>

<p lang="en">If a financial agent keeps getting a portfolio calculation wrong, start by making that step a function whose output you can verify. If it gets the math right but leaves required fields out of a risk report, start with the procedure and output format. Those failure modes line up with a distinction in the FinSkillBench preprint. Jermyn Zhen Yong Bek, Zhuang Qiang Bok, and Zhongtian Sun report that executable tools helped most on computation-heavy workflows, while documentation mattered more when the procedure or output schema was the bottleneck. Interpretive tasks benefited from both. <a href="https://arxiv.org/abs/2610.03564">FinSkillBench preprint</a></p>

<p lang="zh-CN">该基准覆盖组合构建、风险管理和基本面分析，共 12 个子任务、2,603 个任务情境。作者在拆分对照中报告，仅提供工具时得分提高 19.5 个百分点，仅提供人工编写的流程文档时提高 5.6 个百分点。两者一起提供时，增益小于单独增益之和。第二套独立实现的评测框架重现了结果方向，但增益幅度有变化。安排第一轮投入时，可以按故障类型拆开评测，分别记录数值是否正确、流程是否完整、字段是否齐全，再看补上哪种资源能修复最多的现有错误。</p>

<p lang="en">The benchmark covers 2,603 task episodes across 12 subtasks in portfolio construction, risk management, and fundamental analysis. In the authors’ comparison that separated the resources, tools alone improved scores by 19.5 percentage points and human-written procedural documents alone by 5.6 points. The gain from combining them was smaller than the sum of their individual gains. A separately implemented evaluation harness reproduced the direction of the findings, with different effect sizes. To prioritize your own work, score numerical correctness, procedural completeness, and required fields separately. Then see which resource fixes the most failures you already encounter.</p>
