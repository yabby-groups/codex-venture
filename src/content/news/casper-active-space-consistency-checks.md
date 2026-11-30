---
category: "agents"
summaryEn: "In a five-reaction preprint, the structured workflow caught an omitted orbital and an electronic-state crossing that a standalone Claude session missed. Both make concrete validation cases for agent-run calculations."
summaryZh: "一份覆盖五个反应的预印本报告，结构化流程发现了独立 Claude 会话漏判的轨道遗漏与电子态交叉。这两类问题都可作为 Agent 计算流程的验收案例。"
tags: ["casper"]
titleEn: "CASPER caught an orbital missing from a bond-breaking calculation"
titleZh: "CASPER 找出了断键计算中遗漏的轨道"
editorial: {"score": 71, "tier": "standard", "audience": "vertical"}
published: "2026-11-30T13:35:38+08:00"
sources: [{"title": "Autonomous Multireference Quantum Chemistry with Artificial Intelligence Agents", "url": "https://arxiv.org/abs/2611.29902"}]
---
<p lang="zh-CN">在一项过渡金属反应的计算中，CASPER 发现活性空间遗漏了一个参与断键的轨道。Younghwan Kim 等人在 11 月 23 日提交的预印本中报告，结构化工作流在五个过渡金属反应中生成了一致的多参考势能曲线。其中两个反应暴露出独立 Claude 会话漏判的问题，另一个问题是电子态交叉。<a href="https://arxiv.org/abs/2611.29902">CASPER 预印本</a></p>

<p lang="en">In a calculation for a transition-metal reaction, CASPER detected that the active space omitted an orbital involved in breaking a bond. In a preprint submitted on November 23, Younghwan Kim and colleagues reported that their structured workflow produced consistent multireference potential energy profiles for five transition-metal reactions. In two of those reactions, it identified issues that a standalone Claude session missed. The other issue was an electronic-state crossing. <a href="https://arxiv.org/abs/2611.29902">CASPER preprint</a></p>

<p lang="zh-CN">CASPER 把电子结构计算和反复评估串在一起，沿反应路径检查活性空间在成键、断键时是否保持一致。如果正在把这类计算交给 Agent，可以单独检查流程能否找回断键涉及的轨道，并在已知存在电子态交叉的案例上检验它能否识别交叉。论文报告的范围是这五个反应，换到其他反应体系仍需检验。</p>

<p lang="en">CASPER combines electronic-structure calculations with iterative assessment to check whether the active space stays consistent along a reaction pathway as bonds form or break. If you’re handing these calculations to an agent, test whether it can spot an omitted orbital involved in bond breaking and recognize a crossing in a case where one is known to occur. The paper reports results for five reactions. Other reaction systems would need their own validation.</p>
