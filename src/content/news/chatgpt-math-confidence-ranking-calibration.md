---
category: "models"
summaryEn: "ChatGPT averaged 61.7% confidence on a set of open math problems and resolved 10.3%. The same scores still helped rank which problems were more likely to be solved."
summaryZh: "在一批自选的开放数学题上，ChatGPT 平均自报有 61.7% 的把握，实际解决率为 10.3%。这些分数用来安排尝试顺序仍有一定价值。"
tags: ["chatgpt", "calibration", "mathematics"]
titleEn: "ChatGPT’s math confidence helped rank problems but overstated its odds"
titleZh: "ChatGPT 的解题信心分能帮忙排顺序，却高估了胜算"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-02T20:00:42+08:00"
sources: [{"title": "Does a Frontier Large Language Model Know What It Can Solve? A 100-Conjecture Calibration Study", "url": "https://arxiv.org/abs/2611.28827"}]
---
<p lang="zh-CN">ChatGPT 5.6 Sol Ultra 给自己挑了 100 道几何分析中的开放猜想，选题时估计每道至少有五成把握能证明或证伪。审计排除 13 道后，模型尝试解决剩下的 87 道。Ayush Khaitan、Liam Fowl、Tomàs Ortega、Alex Kontorovich 和 Sanjeev Arora 在 2026 年 11 月 21 日提交的预印本中报告，这 87 道题的平均自报成功概率为 61.7%，实际解决率为 10.3%。<a href="https://arxiv.org/abs/2611.28827">论文摘要</a></p>

<p lang="en">ChatGPT 5.6 Sol Ultra picked 100 open conjectures in geometric analysis, rating its chance of proving or disproving each one at 50% or higher. An audit removed 13, and the model attempted the remaining 87. In a preprint submitted on November 21, 2026, Ayush Khaitan, Liam Fowl, Tomàs Ortega, Alex Kontorovich, and Sanjeev Arora report a mean stated success probability of 61.7% across those 87 problems and an observed resolution rate of 10.3%. <a href="https://arxiv.org/abs/2611.28827">Preprint abstract</a></p>

<p lang="zh-CN">这些分数在这批题里仍能提供一点排序依据。研究报告的 AUROC 为 0.714，意味着随机配对一道解出的题和一道未解出的题时，约有七成概率是解出的那道得分更高，同分按半次计。对照 61.7% 和 10.3% 的差距，同一个分数在这批题里更适合辅助决定先试哪道，用来估算总共能解出多少道则会偏高。这个结论来自一次探索性实验，范围限于这批由模型自选、经审计后保留的几何分析题。</p>

<p lang="en">The scores still carried some ranking signal within this set. The reported AUROC of 0.714 means that a randomly paired solved problem and unsolved problem would have the solved one ranked higher about seven times in ten, counting ties as half. Given the gap between 61.7% and 10.3%, the scores were more informative for deciding which problem to try first and too optimistic for estimating how many would be solved. The result comes from an exploratory study of the model-selected geometric analysis problems that passed the audit.</p>
