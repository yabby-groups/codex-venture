---
category: "coding"
summaryEn: "Verticite reports finding evidence for one more question out of 45 after CPU reranking. The project’s PostgreSQL 16 benchmark puts a latency cost on that extra coverage."
summaryZh: "Verticite 的 PostgreSQL 16 文档基准里，CPU 重排让 45 道题中的最后一道也找到了证据。默认开启前，可以把证据召回和检索尾延迟放在一起测。"
tags: ["verticite", "rag", "retrieval", "postgresql"]
titleEn: "Verticite’s CPU reranker found evidence for one more question as p95 rose past eight seconds"
titleZh: "Verticite 重排多找回一道题的证据，检索 p95 升到 8 秒以上"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-12-12T20:00:52+08:00"
sources: [{"title": "sunny-stare/Verticite", "url": "https://github.com/sunny-stare/Verticite"}]
---
<p lang="zh-CN">在 Verticite 项目 README 报告的 PostgreSQL 16 文档问答基准中，45 道可回答的题里，混合检索有 44 道在前五条结果中找到了相关证据。用 CPU 对候选结果重新排序后，45 道题都找到了证据，检索 p95 却从 38 毫秒升到 8 秒以上。p95 是约 95% 的检索能在其内完成的时间。</p>

<p lang="en">In the PostgreSQL 16 documentation benchmark reported in Verticite’s README, hybrid search put relevant evidence in the top five for 44 of 45 answerable questions. Reordering the candidate results on the CPU brought coverage to all 45, while p95 retrieval latency climbed from 38 milliseconds to over eight seconds. That’s the time within which about 95% of retrieval requests finish.</p>

<p lang="zh-CN">如果正在决定要不要默认开启重排，可以用自己的文档问题同时测两项：前五条里有证据的题数，以及检索 p95。再测一轮只在首轮证据不足时触发重排，看看能补回多少题、慢请求要等多久。Verticite 公布的是这组题的检索结果。它的引用校验会检查引文是否出现在所引来源中，完整答案是否正确仍需单独评估。<a href="https://github.com/sunny-stare/Verticite">Verticite 项目与基准说明</a></p>

<p lang="en">If you’re deciding whether to rerank by default, measure both top-five evidence coverage and p95 retrieval latency on your own documentation questions. Then try reranking only when the first pass yields insufficient evidence and measure how many questions it recovers and how long slow requests take. Verticite’s reported figures cover retrieval on this question set. Its citation checker verifies that a quotation appears in the cited source. Full-answer accuracy needs a separate evaluation. <a href="https://github.com/sunny-stare/Verticite">Verticite project and benchmark notes</a></p>
