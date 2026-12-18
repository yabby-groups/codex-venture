---
category: "coding"
summaryEn: "An Alion developer describes four product decisions that favor templates, rules or an estimator, including a welcome-message comparison."
summaryZh: "Alion 开发者分享四处产品决策：从欢迎消息对比，到用规则和估计器处理需要可解释性的任务。"
tags: ["ai-products", "evaluation", "rules", "templates"]
titleEn: "Four places an AI product can reconsider a model call"
titleZh: "AI 产品里，四处值得重新考虑模型调用的地方"
type: "comparisons"
version: "Alion 作者于 2026-12-18 发布的产品记录"
verified: "2026-12-18"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-18T20:05:59+08:00"
sources: [{"title": "Where I took the LLM out: rules, estimators and templates in an AI product", "url": "https://dev.to/dm_maslennikov/where-i-took-the-llm-out-rules-estimators-and-templates-in-an-ai-product-5ab8"}]
---
<p lang="zh-CN">欢迎消息是否值得用模型个性化？Alion 作者 Dmitrii Maslennikov 报告，该产品的欢迎消息回复率无论是否个性化都在 4%–5%，因此采用模板。对开发者来说，这是一个可复用的检查：先比较目标结果，再决定每次调用模型是否带来足够增益。这个结果只说明作者所述的产品场景。</p>

<p lang="en">Does a welcome message need model-generated personalization? Alion author Dmitrii Maslennikov reports that reply rates were 4–5% with or without personalization, so the product uses templates. The useful check for developers is to compare the outcome that matters before paying for a model call on every message. The reported result applies to the author's product context.</p>

<p lang="zh-CN">作者还描述了另外三种选择：公司规模由融合约 40 类证据的估计器判断，模型只是其中一个加权信号；聊天审核使用可解释的模式规则；主职位问题则从分类转向检查六个写入路径，并在所有写入端设置统一关口。审视自己的产品时，可以分别问：结果能否验证、系统能否在证据不足时弃答、逐条调用的成本是否有回报，以及问题是否其实出在数据写入流程。上述数字和过程来自作者对生产查询、评估及代码历史的自述，本站未独立复核。<a href="https://dev.to/dm_maslennikov/where-i-took-the-llm-out-rules-estimators-and-templates-in-an-ai-product-5ab8">阅读 Maslennikov 的原文</a>。</p>

<p lang="en">Maslennikov describes three other choices: an estimator combines roughly 40 kinds of evidence for company size, with the model as one weighted signal; moderation uses explainable pattern rules; and a main-role problem led the team to examine six writing paths and introduce a common gate for writers. When reviewing your own product, ask whether an answer can be checked, whether the system can abstain when evidence is weak, whether per-item model costs produce a measurable return, and whether the problem instead lies in the data-writing flow. These figures and decisions are the author's account of production queries, an evaluation and code history; this publication has not independently verified them. <a href="https://dev.to/dm_maslennikov/where-i-took-the-llm-out-rules-estimators-and-templates-in-an-ai-product-5ab8">Read Maslennikov's account</a>.</p>
