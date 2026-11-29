---
category: "models"
summaryEn: "A preprint alternates vector retrieval with single-hop Wikidata traversal to narrow the search for evidence. For private collections, the first question is whether an available graph covers the relationships users ask about."
summaryZh: "一篇预印本交替使用向量检索和 Wikidata 单跳遍历，逐步收窄证据搜索范围。用于私有文档前，先检查可用图谱是否覆盖用户问题涉及的关系。"
tags: ["rag", "knowledge-graphs", "wikidata", "multi-hop-qa"]
titleEn: "A multi-hop QA design uses one Wikidata hop at a time"
titleZh: "多跳问答怎么缩小搜索范围？这项研究让 Wikidata 每次只走一跳"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-11-29T11:45:43+08:00"
sources: [{"title": "SPARQL-Planned Single-Hop Traversal over a Live Knowledge Graph for Multi-Hop Question Answering", "url": "https://arxiv.org/abs/2611.31771"}]
---
<p lang="zh-CN">多跳问答可能要靠第一份文档里的实体才能找到下一份证据。图谱一次扩展多跳，又可能带回大量干扰段落。一篇 arXiv 预印本尝试把稠密检索和 Wikidata 的单跳遍历交替进行。语言模型用 SPARQL 表达遍历计划，检索系统解析计划并据此遍历，不直接执行生成的查询。</p>

<p lang="en">In multi-hop question answering, an entity in one document can point to the next piece of evidence. Expanding several graph hops at once can pull in distracting passages. An arXiv preprint alternates dense retrieval with single-hop traversal over Wikidata. The language model expresses its traversal plan in SPARQL, and the retrieval system parses the plan to guide traversal without executing the generated query directly.</p>

<p lang="zh-CN">作者在共享语料和问答模型的设置中，对各数据集使用同一配置，报告 HotpotQA 的精确匹配分数为 62.5，MuSiQue 为 37.1。考虑把这个设计用于私有文档时，可以先抽取一批搜索失败的问题，逐个检查推理所需的实体和中间关系是否在可用图谱里。缺失的关系无法为下一轮检索提供约束。</p>

<p lang="en">Using the same configuration across datasets with a shared corpus and reader, the authors report exact-match scores of 62.5 on HotpotQA and 37.1 on MuSiQue. Before trying this design on private documents, sample questions where retrieval failed and check whether the available graph contains the entities and intermediate relationships needed to answer them. A missing relationship cannot narrow the next round of retrieval.</p>
