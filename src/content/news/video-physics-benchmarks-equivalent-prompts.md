---
category: "video"
summaryEn: "A paper reports that rewriting equivalent prompts changed scores and rankings on two video physics benchmarks, making the case for reporting variation across prompts."
summaryZh: "一项论文报告，改写等价提示词会改变两个视频物理基准的评分和排名，因此建议同时报告多种表述下的结果波动。"
tags: ["video-generation", "evaluation", "research"]
titleEn: "Equivalent prompts can change video models’ physics benchmark rankings"
titleZh: "同一场景换个说法，视频模型的物理评测排名可能改变"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-24T02:00:04+08:00"
sources: [{"title": "Does One Prompt Represent a Physical Scenario? Physics Evaluation through Prompt Sets", "url": "https://arxiv.org/abs/2612.36424"}]
---
<p lang="zh-CN">同一个物理场景换一种描述，视频模型在基准测试中的名次就可能变化。一篇论文的作者在固定随机种子的条件下，改写了 VideoPhy-2 和 PhyGenBench 的提示词，保持场景语义和物理含义不变；他们报告，两个基准分别有 35.5% 和 35.7% 的案例出现物理评分变化，官方通过判定有 13.3% 发生翻转。</p>

<p lang="en">A video model’s benchmark ranking can change when the same physical scenario is described differently. The authors of a paper rewrote prompts for VideoPhy-2 and PhyGenBench while preserving their meaning and physics, holding random seeds fixed. They report physical-score changes in 35.5% and 35.7% of cases on the two benchmarks, and flips in 13.3% of official pass decisions.</p>

<p lang="zh-CN">作者称，五个受测模型中有四个在每个基准上的分数排名发生了变化。他们建议对每个场景使用一组经过验证的等价提示词，报告平均分和波动，而不是依靠单条表述。这些结果来自论文所述的五个模型和两个基准；比较其他模型时，仍需看具体提示词和结果分布。</p>

<p lang="en">The authors say four of the five tested models changed position in the score ranking on each benchmark. They propose evaluating each scenario with a validated set of equivalent prompts and reporting both the average and its variation. The finding covers the five models and two benchmarks in the paper; comparisons elsewhere still depend on the prompts and results used.</p>
