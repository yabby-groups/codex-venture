---
category: "models"
summaryEn: "TableRouter routes questions to row retrieval or full-table computation. In the authors’ controlled test, precomputed statistics improved accuracy by up to 40 percentage points even when the model already had every row needed to answer."
summaryZh: "TableRouter 按问题选择检索行或从全表计算。在作者的受控实验中，即使模型已拿到决定答案的所有行，提供预先计算的统计量仍可让准确率最多提高 40 个百分点。"
tags: ["table-question-answering", "retrieval", "aggregation"]
titleEn: "Even with every relevant row, models can get table aggregates wrong"
titleZh: "查大表时，模型拿齐相关行也可能算错汇总"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-29T05:01:54+08:00"
sources: [{"title": "TableRouter: Query-Aware Evidence Construction for Long-Table Question Answering", "url": "https://arxiv.org/abs/2611.32006"}]
---
<p lang="zh-CN">把决定答案的行全部交给模型，汇总题仍可能答错。TableRouter 的作者在受控实验中报告，即使模型已经看到这些行，直接提供算好的统计量仍可让准确率最多提高 40 个百分点。</p>

<p lang="en">A model can get an aggregation question wrong even when it sees every row needed to answer it. In a controlled experiment, the TableRouter authors report that supplying computed statistics improved accuracy by up to 40 percentage points even with all those rows already available.</p>

<p lang="zh-CN">TableRouter 先按问题选择证据形式。一条路径从全表计算与问题相关的统计量，另一条路径检索相关行并附上列摘要。整理后的证据一次交给无需重新训练的模型。作者报告，在三种模型和三个大表基准组成的九组测试里，这套方法比各组最强的单次调用基线高 1.2 至 18.3 个准确率百分点。</p>

<p lang="en">TableRouter picks a form of evidence for each question. One route computes question-specific statistics over the full table. The other retrieves relevant rows and adds column summaries. A frozen model receives the resulting context in a single call. Across nine combinations of three models and three large-table benchmarks, the authors report gains of 1.2 to 18.3 percentage points over the strongest single-call baseline in each setting.</p>

<p lang="zh-CN">给 CSV 或数据库做问答时，可以先看出错的是哪类题。问「哪几笔订单超期」时，相关行便于核对。问「上月超期订单占比多少」时，可以让数据库按口径算好分子和分母，再由模型解释结果。</p>

<p lang="en">For a CSV or database assistant, start by checking which kinds of questions go wrong. For “Which orders were overdue?”, the relevant rows let users check the answer. For “What share of orders were overdue last month?”, the database can compute the numerator and denominator under the reporting rules, then pass the result to the model to explain.</p>
