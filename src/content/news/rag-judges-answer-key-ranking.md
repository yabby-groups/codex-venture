---
category: "models"
summaryEn: "In a photovoltaics benchmark, Claude Opus 5.5 preserved the system ranking with an answer key. Without a key, two local judges put a hallucinating baseline first."
summaryZh: "在一项光伏问答基准中，Claude Opus 5.5 拿到答案键后保留了方案排序。无答案键时，两款本地裁判把一个会编造答案的基线排到了第一。"
tags: ["rag", "evaluation", "model-judges"]
titleEn: "Without an answer key, two RAG judges ranked a hallucinating baseline first"
titleZh: "不给答案键，两款 RAG 裁判把会编造答案的基线排到第一"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-29T07:45:29+08:00"
sources: [{"title": "Reliability of Language-Model Judges for Quantitative Scientific Question Answering: Evidence from Perovskite Photovoltaics", "url": "https://arxiv.org/abs/2611.31269"}]
---
<p lang="zh-CN">在一项钙钛矿光伏问答评测中，两款本地 Qwen 裁判拿不到答案键时，把一个会编造答案的闭卷基线排到了第一。论文作者用 45,441 条实验器件记录计算出 755 道题的标准答案，再用这些答案检验模型裁判对六种检索架构所生成回答的评分。</p>

<p lang="en">In a question-answering benchmark on perovskite photovoltaics, two local Qwen judges ranked a closed-book baseline that produced hallucinated answers first when they had no answer key. The preprint authors computed the answers to 755 questions from 45,441 experimental device records, then used those answers to check how model judges graded responses from six retrieval architectures.</p>

<p lang="zh-CN">Claude Opus 5.5 拿到答案键时，与标准判定的一致性达到 Cohen’s κ = 0.982，六种架构的排序也完全保留。只给题目和待评分回答时，κ 降至 0.557。提供检索证据后，κ 为 0.576。对准备用自动评分榜选 RAG 方案的团队，这项单领域实验给出了两项校验：用一批答案可从数据算出的题检查逐题判定，再看裁判能否保留方案排序。</p>

<p lang="en">With the answer key, Claude Opus 5.5 reached Cohen’s κ = 0.982 against the ground-truth judgments and preserved the exact ranking of all six architectures. Its κ fell to 0.557 with only the question and response and reached 0.576 when given retrieval evidence. For teams using an automated leaderboard to choose a RAG design, this single-domain study suggests two checks. Use questions with computable answers to measure item-level agreement, then see whether the judge preserves the system ranking.</p>
