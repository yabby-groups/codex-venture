---
category: "models"
summaryEn: "A scorer with a pooled F1 of 0.916 had widely different false-positive rates across prompt conditions. The study shows what to check before trusting an A/B result."
summaryZh: "评分器的总体 F1 达到 0.916，各提示条件下的误报率却相差悬殊。判断 A/B 结果是否可靠，需要分别复核两组的评分误差。"
tags: ["llm-evaluation", "prompt-testing", "benchmarks"]
titleEn: "A high-F1 scorer inflated one prompt-test gap by seven points"
titleZh: "总体 F1 超过 0.91 的评分器，把一项提示词差异放大了 7 个百分点"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-11-29T17:15:53+08:00"
sources: [{"title": "Validating the Comparison, Not Just the Scorer: Why Overall Accuracy Can Mislead in Interactive LLM Evaluation", "url": "https://arxiv.org/abs/2610.31678"}]
---
<p lang="zh-CN">一项比较后续提示词的研究发现，相对主要 LLM 标注者，自动评分把「只表达确信」与「中性追问」两种条件下无依据断言的比例差从 2.3 个百分点放大到了 9.3 个百分点。在 11 月 24 日收录的 arXiv v2 摘要中，作者报告，这一估计来自 300 个配对的模型与题目组合，放大量为 7.0 个百分点，95% 置信区间为 1.3 至 12.8 个百分点。这里的比较基准是论文使用的主要 LLM 标注者。</p>

<p lang="en">In a study of follow-up prompts, an automated scorer put the gap in unsupported-claim rates between the certainty-only and neutral conditions at 9.3 percentage points. The study’s primary LLM rater put it at 2.3 points. In the arXiv v2 abstract listed on November 24, the authors report that the estimate used 300 matched model–question pairs. The estimated inflation was 7.0 points, with a 95% confidence interval of 1.3 to 12.8 points.</p>

<p lang="zh-CN">在一组包含 288 条回答的均衡抽查中，评分器的总体 F1 为 0.916，但不同提示条件下的假阳性率从 2.6% 到 33.3% 不等。复核自己的提示词 A/B 评测时，可以抽取同一批题目在两组中的回答，分别检查误报和漏报，再重算组间差值，看看报告中的提升还剩多少。</p>

<p lang="en">In a balanced audit of 288 responses, the scorer’s pooled F1 was 0.916, while false-positive rates ranged from 2.6% to 33.3% across prompt conditions. To audit a prompt A/B test, sample answers to the same questions from both groups, review false positives and false negatives separately, and recalculate the gap to see how much of the reported gain holds up.</p>
