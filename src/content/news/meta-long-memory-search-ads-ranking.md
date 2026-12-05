---
category: "models"
summaryEn: "Meta’s ad ranker retrieves relevant older interactions from an index. The engineering team reports a click-through lift and compares the compute cost with extending the history window."
summaryZh: "Meta 的广告排序模型从索引里找回相关的旧行为。工程团队自报了点击率收益，并把检索方案的计算效率与线性扩展历史的方案做了比较。"
tags: ["meta", "recommendation-systems", "retrieval", "ranking"]
titleEn: "Meta retrieves older interactions for ad ranking"
titleZh: "Meta 为广告排序检索更早的用户行为"
editorial: {"score": 67, "tier": "standard", "audience": "vertical"}
published: "2026-12-05T16:00:22+08:00"
sources: [{"title": "Meta Long Memory Search Modeling: How Meta Is Scaling Extended History Context for Ads Recommendation Modeling", "url": "https://engineering.fb.com/2026/12/04/ml-applications/meta-long-memory-search"}]
---
<p lang="zh-CN">最近 N 条行为记录里可能没有去年的季节性购物信号。Meta 在 12 月 4 日的工程文章里介绍了一种取数方式：把用户互动历史建成索引，为广告推荐检索少量相关记录。文章由 Xiaoyu Chen、Ruichen Wang、Xiao Yang、Pan Chen、Matt Iannone 和 Min Yun 署名。团队借用了检索增强生成的思路，在排序模型使用历史之前，先挑出与当前推荐相关的行为。</p>

<p lang="en">A user’s latest N interactions can miss a seasonal shopping signal from much earlier. In a December 4 engineering post, Meta’s Xiaoyu Chen, Ruichen Wang, Xiao Yang, Pan Chen, Matt Iannone, and Min Yun describe indexing engagement history and retrieving a small set of relevant interactions for ad recommendations. The design borrows from retrieval-augmented generation by selecting relevant history before it reaches the ranking model.</p>

<p lang="zh-CN">作者报告，Facebook Feed 和 Reels 的广告点击率提高了 1%，转化率提高了 1.2%。他们还给出一组计算效率对比，检索方案的效率是线性扩展历史方案的 5 至 10 倍。两类数字回答的是不同问题。排序团队可以用自己的最近 N 条方案做效果基线，再用直接加长历史的方案对照计算开销。这里的数字来自 Meta 自报，适用于其广告推荐场景。<a href="https://engineering.fb.com/2026/12/04/ml-applications/meta-long-memory-search">Meta 工程文章</a></p>

<p lang="en">The authors report a 1% lift in ad click-through rate on Facebook Feed and Reels and a 1.2% lift in conversion rate. Separately, they report 5–10 times the compute efficiency of scaling history linearly. Those figures suggest two comparisons for a ranking team to run on its own system. Use the existing latest-N window as a ranking baseline, and use a longer history window to compare compute costs. The reported figures come from Meta’s ads system. <a href="https://engineering.fb.com/2026/12/04/ml-applications/meta-long-memory-search">Meta engineering post</a></p>
