---
category: "agents"
summaryEn: "A rule with zero interventions may be redundant or may deter risky proposals. Qingfeng explains why the count alone cannot settle the decision."
summaryZh: "规则零次干预可能意味着它多余，也可能意味着它起到了威慑作用；Qingfeng 解释了为何不能只凭这个数字决定删除。"
tags: ["agents", "audit", "testing"]
titleEn: "An agent rule has never intervened. Is it safe to remove?"
titleZh: "代理规则从未干预，能直接删除吗？"
type: "workflows"
version: "Qingfeng 于 2026-12-25 发布的规则审计讨论"
verified: "2026-12-27"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-27T04:00:37+08:00"
sources: [{"title": "The rule that never fired: a zero in your audit column means two opposite things", "url": "https://dev.to/galagent/the-rule-that-never-fired-a-zero-in-your-audit-column-means-two-opposite-things-3fa9"}]
---
<p lang="zh-CN">一条代理规则从未改变过结果，并不足以决定是否删除它。Qingfeng 修正了自己此前的判断：零次干预可能意味着规则已无用，也可能意味着规则的存在改变了代理的行为，让它没有提出最危险的操作。罕见但后果严重的风险，也可能值得保留一条长期未触发的检查。</p>

<p lang="en">A rule that has never changed an agent's outcome has not necessarily earned deletion. Qingfeng revised an earlier claim after considering two explanations for zero interventions: the rule may be redundant, or its presence may have changed the agent's behavior so it never proposed the riskiest actions. A check can also remain worthwhile for a rare but severe failure.</p>

<p lang="zh-CN">审计时，可以把规则、防范的失败、运行次数和改变结果的次数放在一起看，再记录所防风险的严重性。Qingfeng 建议通过金丝雀或消融实验改变规则条件，进一步区分这些解释；单看零值做不到。对审批或高风险工具调用，任何试验都应先考虑失去保护的后果。<a href="https://dev.to/galagent/the-rule-that-never-fired-a-zero-in-your-audit-column-means-two-opposite-things-3fa9">阅读作者的修正</a>。</p>

<p lang="en">For an audit, review each rule alongside the failure it addresses, how often it runs, how often it changes the outcome, and the severity of the protected risk. Qingfeng suggests varying the rule through a canary or an ablation to investigate the competing explanations; the zero alone cannot distinguish them. For approvals or high-risk tool calls, consider the consequences of losing protection before running such a test. <a href="https://dev.to/galagent/the-rule-that-never-fired-a-zero-in-your-audit-column-means-two-opposite-things-3fa9">Read the author's revision</a>.</p>
