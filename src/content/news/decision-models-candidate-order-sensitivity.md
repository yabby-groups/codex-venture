---
category: "models"
summaryEn: "A study of ten decision models found that candidate order can change the result. Tree attention removed that sensitivity in the tested setup without retraining, at a cost of 1.1 percentage points in accuracy."
summaryZh: "一项覆盖十种决策模型的研究发现，候选顺序会改变模型的选择。树形注意力在所测设置中无需重训即可消除顺序敏感性，准确率下降 1.1 个百分点。"
tags: ["decision-models", "evaluation", "tree-attention"]
titleEn: "Will an AI judge change its verdict if you shuffle the options?"
titleZh: "把候选答案换个顺序，AI 裁判会改判吗？"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-29T21:16:02+08:00"
sources: [{"title": "Reducing Order Sensitivity in Decision Models", "url": "https://arxiv.org/abs/2611.31174"}]
---
<p lang="zh-CN">同一批候选只换个顺序，决策模型就可能选中另一个答案。Bodong Liu、Dongyoung Go、Sofian Zalouk 和 Kilian Q. Weinberger 在 11 月 23 日提交的预印本中测试了十种开源和闭源决策模型。他们发现，顺序敏感性随候选增多而加剧，还可能在多步决策中累积。</p>

<p lang="en">Reorder the same candidates and a decision model may pick a different answer. In a preprint submitted on November 23, Bodong Liu, Dongyoung Go, Sofian Zalouk, and Kilian Q. Weinberger tested ten open- and closed-source decision models. They found that order sensitivity grew with the number of options and could compound across multiple decisions.</p>

<p lang="zh-CN">作者比较了八种缓解方法。其中，树形注意力让各候选作为共享上下文的并行分支处理。在论文测试的设置中，它无需重训就消除了顺序敏感性，准确率比基线低 1.1 个百分点。如果工作流用模型挑草稿或选工具，可以固定候选内容，对同一批样本反复换序，按候选身份统计改判率。有标准答案时，再同时检查准确率，因为稳定的选择也可能一直选错。</p>

<p lang="en">The authors compared eight mitigations. One, tree attention, processes each option as a parallel branch of a shared context. In the tested setup, it eliminated order sensitivity without retraining, with accuracy 1.1 percentage points below the baseline. If your workflow uses a model to pick drafts or tools, keep the candidates fixed, shuffle them repeatedly, and track how often the chosen candidate changes by identity. Where you have ground truth, check accuracy too, since a stable choice can still be consistently wrong.</p>
