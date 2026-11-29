---
category: "models"
summaryEn: "A one-institution study found that reviewed rules increased label reuse. With sparse training judgments, withholding automatic non-personal labels for unfamiliar fields eliminated the additional misses in replay."
summaryZh: "单机构试验显示，审核记录衍生的规则能增加标签复用。训练判断不足时，暂停自动把陌生字段标成非个人信息，消除了回放中额外出现的漏标。"
tags: ["pseudragon", "data-governance", "pseudonymization"]
titleEn: "PseuDRAGON reuses approved field labels without changing the local model"
titleZh: "PseuDRAGON 把人工批准的字段标签留在模型外复用"
editorial: {"score": 76, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T20:04:34+08:00"
sources: [{"title": "PseuDRAGON: Knowledge-Guided Local LLMs for Financial-Data Pseudonymization in Closed Networks", "url": "https://arxiv.org/abs/2611.30353"}]
---
<p lang="zh-CN">同一个字段再次进入脱敏流程时，PseuDRAGON 可以按列名查找已获批准的标签。这个面向金融机构封闭网的设计把人工确认和更正保存在本地模型之外，并从审核记录中归纳可复用的规则。审批修改或撤回后，系统会重建派生规则。11 月 24 日的预印本记录显示，在一家机构的 92 个字段上，使用完整训练判断并保持相同审核条件时，规则把可复用标签从 75 个增加到 83 个，作者未观察到复用错误。</p>

<p lang="en">When a field returns to the pseudonymization workflow, PseuDRAGON can look up its approved label by exact column name. Designed for closed financial networks, the system stores human approvals and corrections outside the local model and derives reusable rules from those records. It rebuilds the rules when approvals change or are withdrawn. In the November 24 preprint record, the authors report that rules increased label reuse from 75 to 83 across 92 fields from one institution, with all training judgments available and the same approval checks in place. They observed no reuse errors in that test.</p>

<p lang="zh-CN">审核记录稀疏时，取舍就变了。作者只用四分之一的训练判断做回放，暂停对未见列名自动套用「非个人信息」规则后，规则引入的额外漏标消失了，可复用的标签也减少了。对设计类似流程的团队，这给出一个可测试的起点：先复用名称精确匹配且仍获批准的判断，把陌生字段的非个人信息判定留给人工，再用本机构的审核记录测试何时适合扩大自动复用范围。</p>

<p lang="en">The trade-off changed when fewer reviewed examples were available. In a replay with only a quarter of the training judgments, withholding rules that labeled unseen names as non-personal eliminated the additional misses introduced by those rules, while reducing reuse. A team designing a similar workflow can start with exact-name matches that still have approval, route unfamiliar fields to human review before classifying them as non-personal, and use its own review records to test when broader automation is warranted.</p>
