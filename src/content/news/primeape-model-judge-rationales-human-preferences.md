---
category: "models"
summaryEn: "A benchmark spanning seven languages found that asking model judges to explain themselves did not reliably bring their verdicts closer to human preferences. Swapping answer order and sampling for human review can help audit your own scores."
summaryZh: "一项覆盖七种语言的基准发现，要求模型裁判解释理由，并未稳定提高它与人类偏好的一致性。评测团队可以用回答换序和人工抽检检查自己的评分。"
tags: ["primeape", "model-evaluation", "llm-as-a-judge", "multilingual"]
titleEn: "An AI judge can justify a verdict humans disagree with"
titleZh: "AI 裁判能为人类不认同的判决给出自洽理由"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T19:45:36+08:00"
sources: [{"title": "PRIMEAPE: A Multilingual Benchmark for Fine-Grained Meta-Evaluation of Judge Models", "url": "https://arxiv.org/abs/2611.30925"}]
---
<p lang="zh-CN">PRIMEAPE 的作者发现，模型裁判能写出与自身判决一致的理由，即使人类标注者更喜欢另一个回答。在这项预印本对 12 个开放权重或闭源裁判的评估中，要求裁判解释理由，并未稳定提高判决与人类偏好的一致性。</p>

<p lang="en">The PRIMEAPE authors found that model judges could give reasons consistent with their own verdicts even when human annotators preferred the other answer. In the preprint’s evaluation of 12 open-weight and closed-weight judges, asking for an explanation did not consistently improve agreement with human preferences.</p>

<p lang="zh-CN">这套基准包含 7 种语言的 2,205 对回答和约 1.1 万条人工标注。作者观察到，裁判对排在首位和篇幅更长的回答都有偏好，偏好的程度随语言和评分维度而变。给自己的评测做抽检时，可以把同一对回答交换顺序，记录裁决是否翻转，再按语言和评分维度抽样，让人复核裁判的选择。换序检查的是位置敏感性，人工复核检查的是裁决是否符合人的判断。</p>

<p lang="en">The benchmark includes 2,205 answer pairs across seven languages and about 11,000 human annotations. The authors observed preferences for answers shown first and for longer answers, with effects that varied by language and scoring criterion. To spot-check your own evaluation, swap the order of each sampled pair and record any verdict flips, then sample across languages and criteria for human review. The swap measures sensitivity to position. Human review checks whether the verdict agrees with people’s judgment.</p>
