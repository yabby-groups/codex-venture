---
category: "models"
summaryEn: "In a study of 74 emissions events, plant-aware reranking cut citations to the wrong plant’s permit clauses from 58.1% of reports to zero. The case suggests a simple test for RAG systems that serve multiple customers or sites."
summaryZh: "一项覆盖 74 起排放事件的研究发现，按工厂归属重排后，引用另一家工厂条款的报告占比从 58.1% 降至 0%。多客户或多站点 RAG 系统也可以单独检查这类错引。"
tags: ["rag", "retrieval", "evaluation"]
titleEn: "The permit clause was real. It came from the wrong plant"
titleZh: "RAG 找到了真实的许可证条款，却引错了工厂"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-30T00:02:51+08:00"
sources: [{"title": "Automated Call for Action: RAG-Based Environmental Law Enforcement Screening System", "url": "https://arxiv.org/abs/2611.30423"}]
---
<p lang="zh-CN">一套用于筛查排放事件的 RAG 系统，能找到真实的许可证条款，却会把另一家工厂的条款写进报告。这项 arXiv 预印本研究了 2025 年 3 月的 74 起排放事件。作者报告，采用混合检索时，按规则生成的工厂标签判定，58.1% 的报告引用了另一家工厂的条款。加入考虑工厂归属的重排后，这一比例在该批报告中降至 0%。</p>

<p lang="en">A retrieval-augmented generation system for screening emissions events found real permit clauses and cited them in reports about the wrong plant. In an arXiv preprint covering 74 events from March 2025, the authors report that 58.1% of reports generated with hybrid retrieval cited clauses from the other plant, as determined by rule-based plant labels. Adding plant-aware reranking brought that rate to 0% in the reports studied.</p>

<p lang="zh-CN">这个指标只衡量条款是否引自对应工厂的许可证。做多客户或多站点知识库时，可以把措辞相近、归属不同的文件放进同一组测试，同时检查引文能否在原文中找到，以及原文是否属于当前记录对应的客户或站点。单独统计第二项，就能用同一批样本比较重排前后的跨实体错引率。</p>

<p lang="en">The metric tracks which plant’s permit a citation came from. For a knowledge base serving multiple customers or sites, build a test set with similarly worded documents belonging to different entities. Check both whether the quoted passage exists and whether its source belongs to the customer or site in the current record. Tracking the second check separately lets you compare wrong-entity citation rates before and after reranking on the same cases.</p>
