---
category: "coding"
summaryEn: "Taking the top 10 before applying permissions can hide an answer the user is allowed to read. Use a rank-11 acceptance case to check where vector search and BM25 enforce the same access rule and what each passes to rank fusion."
summaryZh: "先取全库前 10 名再按权限过滤，可能让用户搜不到本来能看的答案。用第 11 名验收用例核对向量检索和 BM25 何时执行同一授权规则，以及各自把哪些片段交给融合。"
tags: ["hybrid-search", "rag", "access-control", "bm25", "rrf"]
titleEn: "Why Hybrid Search Can Miss Answers You’re Allowed to Read"
titleZh: "混合检索为什么会漏掉你有权看的答案"
blocks: [{"kind": "notice", "text": {"en": "This checklist applies to backends that can enforce access rules before each retriever selects its top k. The acceptance case uses hypothetical rankings and has not been run on a specific backend.", "zh": "这份清单适用于能在两路检索各自截取 top-k 前执行授权规则的后端。验收用例采用设定的排序，未经具体后端实测。"}, "title": {"en": "Scope and evidence", "zh": "适用范围与依据"}}]
type: "workflows"
version: "Vector and BM25 backends with pre-ranking access filters"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-11-29T22:02:01+08:00"
sources: [{"title": "Permission-aware hybrid search: put the ACL inside both arms of the query", "url": "https://dev.to/kapilanspec/permission-aware-hybrid-search-put-the-acl-inside-both-arms-of-the-query-4h9e"}]
---
<p lang="zh-CN">团队知识库里有你有权看的答案，混合检索却可能返回空白。沿用 kapilan-spec 在 DEV 上的第 11 名示例，可以用下面的验收清单检查权限规则是否在两路检索截取 top-k 之前生效。 <a href="https://dev.to/kapilanspec/permission-aware-hybrid-search-put-the-acl-inside-both-arms-of-the-query-4h9e">原文</a></p>

<p lang="en">Hybrid search can come back empty even when your team’s knowledge base contains an answer you’re allowed to read. Adapted from kapilan-spec’s rank-11 example on DEV, this acceptance checklist checks whether both retrievers apply the access rule before taking their top k. <a href="https://dev.to/kapilanspec/permission-aware-hybrid-search-put-the-acl-inside-both-arms-of-the-query-4h9e">Original article</a></p>

<h2><span lang="zh-CN">查询验收清单</span><span lang="en">Query acceptance checklist</span></h2>

<ul><li><span lang="zh-CN">用同一条查询和同一个测试用户运行向量检索与 BM25，两路的 k 都设为 10。准备一组测试片段，使两路在不考虑权限时排在前 10 位的片段都对该用户不可见，同一个有权读取的答案片段在两路均排第 11。</span><span lang="en">Run the same query as the same test user through vector search and BM25, with k set to 10 for both. Set up the test chunks so that, before access rules are applied, the top 10 in each branch are inaccessible to the user and the same readable answer chunk ranks 11th in both.</span></li><li><span lang="zh-CN">核对两路是否都在截取各自的 top-k 之前，应用同一条针对当前用户的授权规则。</span><span lang="en">Verify that both retrievers apply the same access rule for the current user before selecting their own top k.</span></li><li><span lang="zh-CN">检查送入融合的两份列表。在设定的排序下，两路的候选列表都应包含原本排第 11 的答案片段，且均不得包含该用户无权读取的片段。</span><span lang="en">Inspect both lists passed to fusion. Under the stipulated rankings, each list should contain the answer chunk that originally ranked 11th, and neither list should contain chunks the user lacks permission to read.</span></li></ul>

<p lang="zh-CN">如果先截取全库前 10 名再过滤，这个用例中的有权片段已经被丢掉。如果只有向量检索应用了权限规则，BM25 仍可能把受限片段交给融合。倒数排名融合（RRF）按片段在输入列表中的名次计分，因此仅在 BM25 列表中出现的片段也可能进入融合结果。</p>

<p lang="en">If a retriever takes the corpus-wide top 10 and filters afterward, it has already dropped the readable chunk in this case. If only vector search applies the access rule, BM25 can still pass restricted chunks to fusion. Reciprocal rank fusion (RRF) scores chunks by their positions in the input lists, so a chunk that appears only in the BM25 list can still reach the merged results.</p>
