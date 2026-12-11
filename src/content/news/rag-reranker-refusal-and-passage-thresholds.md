---
category: "coding"
summaryEn: "Use a small labeled question set to see which answerable queries your reranker gate rejects and which supporting passages your retention rule drops."
summaryZh: "用一小组标注过的问题，分别找出拒答门槛误拦的可答题，以及片段筛选规则丢掉的必要材料。"
tags: ["rag", "reranking", "evaluation"]
titleEn: "When should a RAG system decline to answer? Check more than the reranker score"
titleZh: "RAG 该不该拒答？先用自己的文档校准重排分数"
type: "workflows"
version: "Aaqib Khorasi’s Bedrock Cohere reranking setup, December 10, 2026"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-11T12:00:47+08:00"
sources: [{"title": "How I picked my thresholds, and why I don't fully trust them", "url": "https://dev.to/akhorasi/how-i-picked-my-thresholds-and-why-i-dont-fully-trust-them-3fc2"}]
---
<p lang="zh-CN">一个问题明明无法用现有文档回答，重排器给最相关的片段打了 0.72 分。另一个问题有答案，排第二的片段却只有 0.53 分。这是 Aaqib Khorasi 在自己的 RAG 应用里记录的两个分数。如果用 0.6 统一筛选片段，前一个问题的首选片段会留下，后一个问题的第二名会被丢掉。重排器给片段与问题的相关性打分，文档能否支撑答案还得另查。<a href="https://dev.to/akhorasi/how-i-picked-my-thresholds-and-why-i-dont-fully-trust-them-3fc2">作者记录</a></p>

<p lang="en">The documents couldn’t answer one question, yet its top passage scored 0.72. For another question the documents could answer, the second-ranked passage scored just 0.53. Aaqib Khorasi recorded both scores while testing his RAG app. A fixed passage cutoff of 0.6 would keep the first question’s top hit and drop the second question’s runner-up. The reranker scores how relevant a passage is to the question. Whether the documents support an answer takes a separate check. <a href="https://dev.to/akhorasi/how-i-picked-my-thresholds-and-why-i-dont-fully-trust-them-3fc2">Khorasi’s write-up</a></p>

<p lang="zh-CN">Khorasi 在应用里把两个决定分开。最高分低于 0.2 就提前拒答，目的是挡掉明显不相关的结果。通过门槛后，只保留分数达到当次最高分 85% 的片段，再交给生成和评判环节。0.2 是作者观察 Bedrock 上的 Cohere 重排分数后定下的起点，仍待用带标签的真实用户问题校准。</p>

<p lang="en">Khorasi’s app makes two decisions. It declines early if the best score falls below 0.2, a gate intended to catch clearly irrelevant results. Once a query passes, the app keeps passages scoring at least 85% of that query’s top score and proceeds to answer generation and judging. Khorasi chose 0.2 as a starting point after observing Cohere reranker scores on Bedrock. It still needs calibration against labeled questions from real users.</p>

<p lang="zh-CN">给自己的文档问答系统做一轮小测时，先挑一批有代表性的问题，标明当前文档能否回答，并给可答题标出支撑答案所需的片段。用同一套检索和重排配置保存每道题的候选片段及分数。先试几档最高分门槛，分别记下被误拒的可答题和通过门槛的不可答题。再对通过门槛的可答题试几档保留比例，检查哪些必要片段被删掉。如果某个必要片段根本没出现在候选里，也要单独记下来，因为调低保留比例找不回它。</p>

<p lang="en">To run a small check on your own document QA system, label a representative set of questions by whether the current documents can answer them. For each answerable question, mark the passages needed to support the answer. Save the candidates and scores for each query using the same retrieval and reranking setup. Try a few minimum top scores and record which answerable questions each setting rejects and which unanswerable ones it lets through. Then vary the retention ratio for answerable questions that pass and check which supporting passages get dropped. Track any required passage missing from the candidate list separately, since lowering the ratio can’t bring it back.</p>
