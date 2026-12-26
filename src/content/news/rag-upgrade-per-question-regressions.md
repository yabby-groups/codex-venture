---
category: "coding"
summaryEn: "Compare expected sources question by question across repeated index builds: an overall retrieval gain can conceal individual regressions."
summaryZh: "重复构建索引并逐题比较预期来源，可以发现总体检索命中数掩盖的个别回退。"
tags: ["rag", "retrieval", "evaluation"]
titleEn: "A RAG upgrade can improve the score and still lose sources"
titleZh: "RAG 升级后总分提高，为什么还有问题丢了来源？"
type: "workflows"
version: "Author-reported comparison of defaults as of 2025-01-01 and 2026-12-25"
verified: "2026-12-26"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-26T12:06:30+08:00"
sources: [{"title": "I upgraded six RAG libraries by two years and asked the same questions again", "url": "https://dev.to/danielfullsite/i-upgraded-six-rag-libraries-by-two-years-and-asked-the-same-questions-again-2oj1"}]
---
<p lang="zh-CN">升级检索库后，整体命中数上升，仍可能有原本能回答的问题丢失来源。danielfullsite 报告，在其默认配置实验中，LanceDB 对 300 个科学问题的前五条结果来源命中数从 214 升至 231；与此同时，有 8 个问题在旧版本的三次运行中都命中，在新版本的三次运行中却都没有命中。</p>

<p lang="en">A retrieval library upgrade can improve the overall hit count while losing sources for questions that used to work. In danielfullsite’s reported default-configuration experiment, LanceDB’s source hits in the first five results rose from 214 to 231 across 300 scientific questions. Yet eight questions had a hit in all three old-version runs and none in the three new-version runs.</p>

<p lang="zh-CN">升级前，可以保存一组问题及各自预期的来源，在相同文档和问题上分别运行新旧版本，并逐题记录预期来源是否出现在前五条结果中。作者为每个版本重建索引三次，并把旧版三次均命中、新版三次均未命中的问题记为丢失；反向情况记为新增命中。这样既能看总数，也能找出值得单独检查的回退。</p>

<p lang="en">Before upgrading, keep a set of questions with an expected source for each. Run old and new versions against the same documents and questions, recording per question whether the source appears in the first five results. The author rebuilt each version’s index three times, counting a question as lost only when all three old runs hit and none of the new runs did; the reverse counted as found. This exposes regressions to inspect alongside the aggregate.</p>

<p lang="zh-CN">这些结果来自作者对六个库默认设置的比较，使用科学问题、英语和西班牙语问题等数据；它们不能预测其他数据或配置的表现。对自己的应用，应根据实际检索条数和问题集调整检查。</p>

<p lang="en">These results come from the author’s comparison of six libraries using their defaults and datasets including scientific, English and Spanish questions. They do not predict performance on other data or configurations. Adapt the cutoff and question set to your own application.</p>
