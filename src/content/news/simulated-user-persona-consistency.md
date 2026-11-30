---
category: "models"
summaryEn: "A preprint uses self-ratings and two kinds of scenario responses to check whether simulated users behave consistently with their personas, even when external personality labels are unavailable."
summaryZh: "一篇预印本用一次性格自评和两类情境回答，检查模拟用户的行为是否符合自身画像，即使手头没有外部人格标注也能做这项检查。"
tags: ["user-simulation", "personas", "evaluation"]
titleEn: "A way to check whether simulated users stay in character"
titleZh: "没有外部标注，怎么检查模拟用户是否前后一致"
editorial: {"score": 74, "tier": "standard", "audience": "adjacent"}
published: "2026-11-30T15:33:46+08:00"
sources: [{"title": "Evaluating Persona Consistency in LLM User Simulators Without External Reference Annotations", "url": "https://arxiv.org/abs/2611.30280"}]
---
<p lang="zh-CN">让模拟用户先做一次性格自评，再回答两组情境题，可以检查它的行为是否符合自述。Anping Zhang 等人在 2026 年 11 月 23 日提交的预印本中，把量表自评、无需裁判模型打分的情境选择题，以及由另一模型评分的开放回答，映射到 BFI-2 的同六项人格维度，分别计算两组行为得分与自评的相关性。</p>

<p lang="en">Ask a simulated user to rate its personality once, then respond to two sets of scenarios. The responses give you a way to check whether its behavior lines up with its self-description. In a preprint submitted on November 23, 2026, Anping Zhang and colleagues mapped a rating-scale self-report, scenario choices scored without a judge model, and open-ended answers scored by an LLM onto the same six BFI-2 facets. They then correlated each behavioral profile with the self-report.</p>

<p lang="zh-CN">作者在 WildChat、LMSYS 和 Personality Database 上发现，补充过画像的角色比直接使用原对话构建的角色更贴近自评。在有社区标注的 Personality Database 上，两种评法对构建策略给出了相同的排序。做客服或产品对话测试时，可以用同一组场景比较原对话与整理后的画像，把自评相关性记作角色内部一致性，再单独用真实用户数据评估代表性。</p>

<p lang="en">Across WildChat, LMSYS, and the Personality Database, the authors found that enriched profiles produced behavior closer to the persona’s self-ratings than raw dialogue did. On the Personality Database, the self-anchored method ranked persona construction strategies in the same order as the community annotations did. For support or product testing, teams can compare raw dialogue and enriched profiles on the same scenarios, record agreement with self-ratings as internal consistency, and use real user data to assess representativeness separately.</p>
