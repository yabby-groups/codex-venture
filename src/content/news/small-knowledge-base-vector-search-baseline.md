---
category: "coding"
summaryEn: "Start with keyword and vector search on the same documents. Use top-three hits to choose a retrieval method, then measure latency and updates to decide whether you need a vector database."
summaryZh: "用同一批文档比较关键词和向量检索的前三命中率，再测查询延迟和更新速度，判断小型知识库是否需要向量数据库。"
tags: ["vector-search", "retrieval", "rag"]
titleEn: "Does your small knowledge base need a vector database? Test search locally first"
titleZh: "小知识库要上向量数据库吗？先在本地比搜索"
blocks: [{"kind": "notice", "text": {"en": "The source headline says 40 questions and the body describes 60. The figures here cover only the 20 paraphrased queries with explicit top-three counts.", "zh": "原文标题写了 40 道题，正文提到 60 道。本文只采用明确给出前三命中次数的 20 条改写问法。"}, "title": {"en": "Which queries the numbers cover", "zh": "这组数字覆盖哪些问题"}}]
type: "comparisons"
version: "2026-12-02 write-up · EmbeddingGemma laptop comparison"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-12-03T20:00:35+08:00"
sources: [{"title": "What Is a Vector Database? Keyword Search vs Meaning Search on 40 Questions", "url": "https://dev.to/vladimir_beskorovainyi/what-is-a-vector-database-keyword-search-vs-meaning-search-on-40-questions-1pk4"}]
---
<p lang="zh-CN">同一个退款问题，用户可以用和帮助文档几乎完全不同的词来问。在 Vladimir Beskorovainyi 的笔记本测试中，同一批 60 份文档面对 20 条改写问法，关键词搜索有 9 次把正确文档排进前三，使用 EmbeddingGemma 的向量搜索有 20 次。作者没有部署数据库。这组数字只适用于他的样本。<a href="https://dev.to/vladimir_beskorovainyi/what-is-a-vector-database-keyword-search-vs-meaning-search-on-40-questions-1pk4">Beskorovainyi 的测试记录</a></p>

<p lang="en">A customer can ask about a refund using almost none of the words in the help article. In Vladimir Beskorovainyi’s laptop test across 60 documents, keyword search put the right document in the top three for 9 of 20 paraphrased queries. Vector search using EmbeddingGemma did so for all 20. He ran the comparison without a database. Those counts describe his sample. <a href="https://dev.to/vladimir_beskorovainyi/what-is-a-vector-database-keyword-search-vs-meaning-search-on-40-questions-1pk4">Beskorovainyi’s test write-up</a></p>

<p lang="zh-CN">先拿自己的帮助文档做一轮。为每道题标出可以回答它的文档，把查询分成口语改写和精确术语或错误码两组。用同一批文档跑关键词和向量检索。向量检索可以先在本地用同一个模型为文档和问题生成向量，再按相似度排序。每组分别数有多少题在前三条结果里找到了至少一份正确文档，并翻看漏掉的题。这样能看出一种检索方式对改写问法的收益，以及它在精确查询上的表现。</p>

<p lang="en">Try the comparison on your own help docs. Mark which documents can answer each question, then group the queries into paraphrases and exact terms or error codes. Run keyword and vector retrieval against the same corpus. For a local vector baseline, use the same embedding model for documents and queries, then rank by similarity. Within each group, count how often at least one correct document appears in the first three results and inspect the misses. That lets you see how much vector search helps with paraphrases and how it handles exact queries.</p>

<p lang="zh-CN">检索效果达到要求后，再用预计的访问量和更新频率测试本地索引。记录查询延迟，并量一下增删文档后，新结果多久能被搜到。如果本地方案满足这些要求，可以先沿用。若并发查询或更新让它达不到目标，再用同一批查询和更新负载评估向量数据库。</p>

<p lang="en">Once retrieval quality meets your needs, exercise the local index at your expected query volume and update rate. Measure query latency and how long additions and deletions take to show up in results. Keep the local setup if it meets those requirements. If concurrent queries or updates push it past your targets, evaluate a vector database with the same query and update workload.</p>
