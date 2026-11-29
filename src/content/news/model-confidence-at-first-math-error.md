---
category: "models"
summaryEn: "In a four-model math study, step-by-step confidence scores barely distinguished mistakes from sound reasoning. Test that signal before using it to trigger automatic backtracking."
summaryZh: "在四个开放权重模型的数学实验中，逐步自报置信度区分对错的能力接近随机。用它触发自动回退前，可以先测试它会漏掉多少首错。"
tags: ["reasoning", "confidence", "evaluation"]
titleEn: "Four models still reported over 95% confidence at their first math error"
titleZh: "四个模型在数学题首次出错时，自报置信度仍超过 95%"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-29T19:15:28+08:00"
sources: [{"title": "Language Models Steer on Injected Uncertainty Tokens, but Fail to Self-Monitor In Situ", "url": "https://arxiv.org/abs/2611.31228"}]
---
<p lang="zh-CN">四个开放权重模型在数学题推理中第一次出错时，各模型在这些位置的自报置信度仍处于 95.1% 至 99.9% 的范围。预印本作者在 15,200 次作答中分析了 2,017 处推理错误。在相同步骤位置，自报置信度区分对错的 AUROC 为 0.500 至 0.561，接近随机区分的水平。<a href="https://arxiv.org/abs/2611.31228">arXiv 预印本</a></p>

<p lang="en">When four open-weight models made their first reasoning error on math problems, their reported confidence at those points still ranged from 95.1% to 99.9% across models. The preprint authors analyzed 2,017 reasoning errors across 15,200 attempts. Comparing steps at the same position, reported confidence distinguished correct steps from mistakes with AUROCs of 0.500 to 0.561, close to chance. <a href="https://arxiv.org/abs/2611.31228">arXiv preprint</a></p>

<p lang="zh-CN">实验中，研究者在已知错误的位置提供了低置信度提示，模型会改变后续推理。部署自动回退时，定位第一处错误本身就需要评估。可以先用有步骤级判定的样本，统计置信度阈值会漏掉多少首错，再与计算器或约束校验的触发结果比较。</p>

<p lang="en">In the experiment, the researchers supplied a low-confidence cue at a known error location, and the models changed their subsequent reasoning. For automatic backtracking, locating the first mistake is itself a task to evaluate. Use examples with step-level judgments to count how many first errors a confidence threshold misses, then compare its triggers with those from a calculator or constraint check.</p>
