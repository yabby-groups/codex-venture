---
category: "models"
summaryEn: "DecisionReplay uses saved outputs from 17 commercial decision models to compare accuracy, cost and latency without making new model calls."
summaryZh: "DecisionReplay 用 17 个商业决策模型的调用记录离线比较准确率、费用和延迟，无需重新调用模型。"
tags: ["decisionreplay"]
titleEn: "DecisionReplay study finds pooling every model lowered accuracy"
titleZh: "DecisionReplay 离线回放发现，汇合所有模型反而降低了准确率"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-30T10:16:29+08:00"
sources: [{"title": "DecisionReplay: A Corpus and Offline Simulator for Ensembling Decision Models", "url": "https://arxiv.org/abs/2611.34627"}]
---
<p lang="zh-CN">Dean Ariel 和 Seffi Cohen 在 11 月 25 日提交的 DecisionReplay 预印本中报告，把全部模型的输出汇合起来，准确率比在每项基准上选用一个表现出色的单模型低 2.7 个百分点。两个模型都答错时，有 72% 的情况选中了同一个错误选项。作者测试的最佳路由策略以单模型基线 64% 的费用追平了它的准确率。<a href="https://arxiv.org/abs/2611.34627">arXiv 预印本</a></p>

<p lang="en">In the DecisionReplay preprint submitted on November 25, Dean Ariel and Seffi Cohen report that pooling every model’s output scored 2.7 percentage points below using one well-chosen model per benchmark. When both models in a pair were wrong, they picked the same wrong option 72% of the time. The best routing policy the authors tested matched the single-model baseline’s accuracy at 64% of its cost. <a href="https://arxiv.org/abs/2611.34627">arXiv preprint</a></p>

<p lang="zh-CN">数据集保存了 17 个商业决策模型在 35 项基准上的逐选项概率，以及每次调用的 token 数、账单费用和实测延迟。模拟器用同一批记录回放单模型、组合、路由和级联策略，无需再次请求模型。结果适用于论文收录的选项式任务。给自己的分类或分流流程加第二个模型前，可以先在同一批样本上设好单模型基线，再比较准确率、费用和延迟，并检查两个模型答错的题有多少重合。</p>

<p lang="en">The dataset records per-option probabilities from 17 commercial decision models across 35 benchmarks, along with token counts, billed costs and measured latency for each call. The simulator replays single-model, ensemble, routing and cascade policies on those records without making new model calls. The findings cover the fixed-option tasks in the paper. Before adding a second model to a classification or triage workflow, set a single-model baseline on the same examples, then compare accuracy, cost and latency and check how often the two models miss the same items.</p>
