---
category: "coding"
summaryEn: "On Spider, researchers calibrated a threshold against an error budget for accepted queries. For a data assistant, the other number to measure is how many results the threshold sends to review."
summaryZh: "研究者在 Spider 上按放行错误率预算校准了查询置信度阈值。用于数据助手时，还要测这个门槛会把多少结果送去复核。"
tags: ["text-to-sql", "calibration", "human-review"]
titleEn: "The SQL ran. Does the answer need human review?"
titleZh: "SQL 跑通了，答案还要人工复核吗？"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-29T22:45:43+08:00"
sources: [{"title": "Know When to Abstain: Conformal Confidence Estimation for Text-to-SQL", "url": "https://arxiv.org/abs/2611.31190"}]
---
<p lang="zh-CN">SQL 能正常执行，仍可能答错用户的问题。作者在 Spider 基准上报告，直接接受全部生成查询时，22.6% 的查询出错。把已放行查询的错误率预算设为 15%、置信参数 δ 设为 0.1 后，10 个重采样划分都找到了通过该方法统计检验的阈值。<a href="https://arxiv.org/abs/2611.31190">Text-to-SQL 预印本</a></p>

<p lang="en">A SQL query can run successfully and still answer the wrong question. On the Spider benchmark, the authors report that 22.6% of generated queries were wrong when all were accepted. With a 15% error budget for accepted queries and δ set to 0.1, the method certified a threshold on each of 10 resampled splits. <a href="https://arxiv.org/abs/2611.31190">Text-to-SQL preprint</a></p>

<p lang="zh-CN">方案先让一个模型写 SQL 并执行，再让另一个模型检查查询和返回结果。团队可以用带标准答案的内部查询校准放行门槛，将低于门槛的结果交给人工复核，并同时记录放行错误率、放行比例和第二次模型调用的开销。现有摘要摘录没有给出 Spider 在该门槛下的实际放行比例，因此还无法据此估算人工复核量。</p>

<p lang="en">One model writes and executes the SQL, and a second model reviews the query and its result. A team can calibrate a threshold on internal questions with reference answers, route results below it to human review, and track the error rate among accepted queries, the share accepted, and the cost of the second model call. The available abstract excerpt leaves out the share accepted at that threshold on Spider, so it cannot establish the likely review workload.</p>
