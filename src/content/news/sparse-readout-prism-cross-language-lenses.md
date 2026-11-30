---
category: "models"
summaryEn: "At one Ministral-3-8B layer, English- and Chinese-fitted lenses disagreed on the top token for every tested prompt. Same-language refits provide a baseline for deciding how much to read into cross-language differences."
summaryZh: "在 Ministral-3-8B 的某一层，用英语和中文语料拟合的镜头对所有测试提示给出了不同的首选 token。同语言重拟合可以为判断跨语言差异提供基线。"
tags: ["interpretability", "multilingual", "logit-lens"]
titleEn: "Changing the lens’s training language changed every top-token reading at one layer"
titleZh: "换一种语言拟合读出镜头，某一层的首选 token 全变了"
editorial: {"score": 75, "tier": "standard", "audience": "vertical"}
published: "2026-11-30T14:15:49+08:00"
sources: [{"title": "Sparse Readout Prism: Explaining Logit-Lens Scores in Features Instead of Tokens", "url": "https://arxiv.org/abs/2609.01936"}]
---
<p lang="zh-CN">在 Ministral-3-8B 的某一层，两组使用英语和中文语料拟合的 Jacobian 镜头对照中，同一提示的首选 token 在所有测试提示上都不一致。在这一层，用同一种语言重拟合镜头时，不一致比例最高为 10%。Matteo He 等人在 11 月 23 日修订的 arXiv 预印本 v2 中报告了这个结果。镜头把中间层的隐藏状态映射为 token 得分，实验中的隐藏状态相同，变化来自镜头的拟合语料。</p>

<p lang="en">At one layer of Ministral-3-8B, English- and Chinese-fitted Jacobian lenses disagreed on the top token for every tested prompt in two comparisons. Refitting with the same language produced at most 10% disagreement at that layer. Matteo He and colleagues reported the result in the second version of their arXiv preprint, revised November 23. The lenses map intermediate hidden states to token scores. The hidden states stayed fixed while the fitting corpus changed.</p>

<p lang="zh-CN">作者还用 Sparse Readout Prism 把 token 得分拆成稀疏特征的贡献。在 Qwen3.5-9B 的一组英德 Jacobian 镜头对照中，某一层有 81% 的提示在两个镜头各自的首选 token 得分中共享同一个主导特征。用首选 token 解读中间层时，可以先以同语言重拟合作为波动基线，再比较跨语言差异。遇到读数不一致，还可以检查得分是否由同一个特征主导。</p>

<p lang="en">The authors also used Sparse Readout Prism to break token scores down into contributions from sparse features. At one layer of Qwen3.5-9B, the same feature dominated the two lenses’ respective top-token scores for 81% of prompts in an English–German Jacobian lens comparison. When interpreting a layer through its top tokens, use same-language refits to establish a baseline before comparing across languages. Where the readings differ, check whether the same feature drives both scores.</p>
