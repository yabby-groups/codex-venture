---
category: "models"
summaryEn: "Needwise tracks which requirements a user changes and gives each listing a separate verdict for each requirement. Its Google Local experiment measures ranking when the catalog omits the attributes being evaluated."
summaryZh: "Needwise 跟踪用户改动了哪些要求，并对每个候选项逐条给出判断。论文在 Google Local 上测试了目录缺少待评属性时的排序表现。"
tags: ["recommendation", "conversation-state", "ranking"]
titleEn: "How Needwise drops a requirement when the user changes their mind"
titleZh: "用户说「停车不用了」，Needwise 怎么撤掉这条要求？"
editorial: {"score": 79, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T16:15:53+08:00"
sources: [{"title": "Needwise: Generation-Free Conversational Recommendation from Need-Level Typed Decisions", "url": "https://arxiv.org/abs/2611.31175"}]
---
<p lang="zh-CN">用户说「停车不用了」时，推荐系统得撤掉停车要求，同时记住预算和地点。Needwise 预印本提出用固定选项判断每一轮如何修改已有需求，并给候选项逐条标记「支持」「矛盾」或「未知」。排序先处理品类、地点和价格，再综合整体判断与逐项判断。<a href="https://arxiv.org/abs/2611.31175">论文记录</a></p>

<p lang="en">When a user says “Never mind about parking,” a recommender needs to drop the parking requirement while keeping the budget and location. The Needwise preprint proposes using fixed-choice decisions to update existing requirements at each turn and marking each candidate as supporting, contradicting, or having unknown status for each requirement. Ranking gives item type, location, and price priority, then combines an overall judgment with the individual verdicts. <a href="https://arxiv.org/abs/2611.31175">Paper record</a></p>

<p lang="zh-CN">在隐藏待评属性的 Google Local 实验里，作者报告 Needwise-HF 的 nDCG@10 为 0.383，GPT-6 Sol 对照为 0.343。作者也报告，在 Google Local 和 Yelp 上，与最强的 LLM 排序对照相比，Needwise-HF 的差异未达统计显著。做产品回归测试时，可以先检查目录未提及停车的商家是否标为「未知」，再撤回停车要求，检查该条件是否退出排序、预算是否继续生效。</p>

<p lang="en">In the Google Local experiment with graded attributes withheld, the authors report an nDCG@10 of 0.383 for Needwise-HF and 0.343 for the GPT-6 Sol baseline. They also report no statistically significant difference between Needwise-HF and the strongest LLM ranker on Google Local or Yelp. A product regression test can check that a listing with no mention of parking gets an “unknown” verdict, then withdraw the parking requirement and check that it drops out of ranking while the budget still applies.</p>
