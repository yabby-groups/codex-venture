---
category: "models"
summaryEn: "On 150 competition math problems, running programs corrected more errors than it introduced at every tested threshold. Cross-model review showed no advantage over using the more accurate model alone."
summaryZh: "在 150 道竞赛数学题上，执行程序在每个受测阈值下都纠错多于引错。研究未发现跨模型复核优于直接使用较准的模型。"
tags: ["reasoning", "majority-vote", "verification"]
titleEn: "Running programs helped correct wrong majority votes on competition math"
titleZh: "竞赛数学多数票出错后，跑程序复核纠错多于引错"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-11-29T15:33:00+08:00"
sources: [{"title": "When Does Overriding the Majority Vote Help?", "url": "https://arxiv.org/abs/2611.31165"}]
---
<p lang="zh-CN">对同一道竞赛数学题采样 16 次后，多数票如果选错，正确答案往往根本没出现在这 16 个回答里。一篇预印本用三个开放推理模型测试了 150 道题，比较继续用同一模型推理、执行程序和换模型复核这三种改判方式。同模型继续推理很少改判。执行程序在每个受测一致性阈值下纠正的错误都多于新引入的错误。<a href="https://arxiv.org/abs/2611.31165">arXiv 预印本</a></p>

<p lang="en">When a majority vote across 16 answers picked the wrong answer to a competition math problem, the correct answer was often missing from the pool altogether. The authors of a preprint tested three open reasoning models on 150 problems and compared three ways to override the vote. More reasoning from the same model rarely changed the answer. Executing programs corrected more errors than it introduced at every agreement threshold tested. <a href="https://arxiv.org/abs/2611.31165">arXiv preprint</a></p>

<p lang="zh-CN">换模型复核改善了部分较弱的投票基线。研究也比较了直接调用较准模型的做法，即使后者只独立采样 8 次，仍未发现跨模型复核有优势。最严格的阈值下，实际改判的题目很少。给可用程序检验的任务分配预算时，可以分别记录初始候选是否含正确答案、复核纠正了几题、又改错了几题，并把直接用较准模型采样列入对照。</p>

<p lang="en">Cross-model review improved some weaker voting baselines. The study found no advantage over using the more accurate model alone, even when it drew just eight standalone answers. At the strictest thresholds, overrides affected very few problems. For tasks that can be checked programmatically, a budget comparison can track whether the initial pool contains a correct answer, how many errors each review method fixes, and how many it introduces, alongside a baseline that samples directly from the more accurate model.</p>
