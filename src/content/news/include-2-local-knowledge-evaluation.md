---
category: "models"
summaryEn: "INCLUDE-2.0 pairs regional questions with English translations across 91 languages. Its authors find a performance gap between locally grounded knowledge and widely documented regional facts."
summaryZh: "INCLUDE-2.0 为覆盖 91 种语言的地区题目配上英文译本。作者发现，前沿模型更容易答错依赖当地资料与文化背景的问题。"
tags: ["include-2-0", "multilingual-evaluation", "localization"]
titleEn: "Does your multilingual model know the local facts?"
titleZh: "模型会说当地语言，你测过它懂多少本地事吗？"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-11-29T03:31:24+08:00"
sources: [{"title": "INCLUDE-2.0: Disentangling Knowledge Gaps in Multilingual LLM Evaluation", "url": "https://arxiv.org/abs/2611.31255"}]
---
<p lang="zh-CN">INCLUDE-2.0 的作者报告，他们测试的前沿模型在依赖当地资料与文化背景的题目上，表现弱于广泛记载的地区事实题。这个预印本基准收录超过 22 万道来自当地原生资料的题目，覆盖 91 种语言、86 个国家和 127 个语言与国家组合。每题都标注了地区知识类型，并附有英文译本。<a href="https://arxiv.org/abs/2611.31255">INCLUDE-2.0 预印本</a></p>

<p lang="en">The INCLUDE-2.0 authors report that the frontier models they tested did worse on questions grounded in local sources and culture than on widely documented facts about a region. The preprint benchmark contains more than 220,000 questions drawn from native regional sources, spanning 91 languages, 86 countries, and 127 language–country pairs. Each item carries a regional knowledge label and an English translation. <a href="https://arxiv.org/abs/2611.31255">INCLUDE-2.0 preprint</a></p>

<p lang="zh-CN">做多语客服验收时，可以在同一市场准备两组题，一组取广泛记载的地区事实，另一组从当地机构或社区资料取题。每道题保留本地语言版和英文版，再按题型分别看两种语言的答题结果。这样能看出错误是否集中在某种语言，还是同一道本地知识题换成英文也容易答错。</p>

<p lang="en">For a multilingual support evaluation, build two sets of questions for the same market. Draw one from widely documented regional facts and the other from local institutions or community materials. Keep a local-language and an English version of each question, then review the two languages’ results within each group. That can reveal whether errors cluster in one language or persist when the same local knowledge question is asked in English.</p>
