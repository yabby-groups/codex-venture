---
category: "models"
summaryEn: "FormaFin turns loan clauses into solver-ready formulas. Its authors report 94.8% benchmark accuracy for a 7B model, giving monitoring teams a starting point for evaluating reusable rules."
summaryZh: "FormaFin 把贷款条款转换成求解器可用的公式。作者报告，7B 模型在基准上的准确率为 94.8%，为信贷团队评估可复用规则提供了一个起点。"
tags: ["finance", "formal-methods", "evaluation"]
titleEn: "FormaFin uses a small model to turn loan covenants into reusable rules"
titleZh: "FormaFin 用小模型把贷款契约里的财务阈值变成可复用规则"
editorial: {"score": 66, "tier": "standard", "audience": "vertical"}
published: "2026-11-30T13:05:29+08:00"
sources: [{"title": "FormaFin: Verifiable Financial Analysis with Solver-Guided Reinforcement Learning", "url": "https://arxiv.org/abs/2611.28881"}]
---
<p lang="zh-CN">一项贷款契约如果要每季度核对，合同里的财务阈值可以先转成一条可重复运行的规则。Bethel Hall 和 William Eiers 在 2026 年 11 月 21 日提交的 FormaFin 预印本里训练小型开放语言模型，把自然语言条款转换成可供 SMT 求解器使用的公式。作者报告，7B 规则转换模型在企业贷款监测评测中达到 94.8% 的准确率。该基准包含 143 份贷款协议和 2,527 道题。</p>

<p lang="en">When a loan covenant needs checking every quarter, its financial threshold can be expressed as a rule that runs repeatedly. In the FormaFin preprint submitted on November 21, 2026, Bethel Hall and William Eiers trained small open language models to translate natural-language clauses into formulas an SMT solver can use. The authors report 94.8% accuracy for a 7B formalizer on their corporate loan monitoring benchmark, which contains 143 loan agreements and 2,527 questions.</p>

<p lang="zh-CN">信贷监测团队可以先挑阈值明确、经常核算的条款，人工核对公式是否忠实表达合同，再评估用求解器重复核算能省多少工作。求解器按写入的公式判断，公式里的口径和例外仍要与原文对照。94.8% 是作者在该基准上的结果，生产适用性需要用团队自己的合同和数据验证。</p>

<p lang="en">A credit monitoring team could start with clauses that have explicit thresholds and are checked frequently. Have someone verify each formula against the agreement, then assess how much work a solver saves on repeated checks. The solver evaluates the formula it receives, so definitions and exceptions still need to be checked against the contract. The 94.8% figure comes from the authors’ benchmark. Production suitability needs validation on the team’s own contracts and data.</p>
