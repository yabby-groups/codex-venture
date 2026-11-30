---
category: "models"
summaryEn: "Across 157 matched tasks, omission rates missed a Bengali–English performance gap that appeared when answers were scored for correctness and completeness."
summaryZh: "一项包含 157 道配对任务的研究发现，只统计漏答会错过孟加拉语和英语之间的质量差距。把答错和答得不完整纳入评分后，差距才显现。"
tags: ["evaluation", "multilingual", "bengali"]
titleEn: "Counting omissions missed a Bengali task-completion gap"
titleZh: "只数漏答，漏掉了孟加拉语的整题完成率差距"
editorial: {"score": 89, "tier": "featured", "audience": "core"}
published: "2026-11-30T14:06:18+08:00"
sources: [{"title": "Beyond Omission: Measuring Critical-Information Fulfillment of Large Language Models in Bengali and English", "url": "https://arxiv.org/abs/2611.29299"}]
---
<p lang="zh-CN">在 Avijit Roy 于 11 月 22 日提交的预印本中，孟加拉语和英语回答的关键漏答率都接近零，研究也未检测到两者在这项指标上的差异。换成衡量要点是否真正答到位的指标，孟加拉语的关键覆盖低了 5.0 个百分点，严格整题成功率低了 9.3 个百分点。两项差距都来自受测的 Qwen3.5-9B 和 Gemma 4 12B，受测的 GPT-6.1 Sol 未出现这两项差距。</p>

<p lang="en">In a preprint submitted by Avijit Roy on November 22, critical omissions were near zero in both Bengali and English responses, with no detectable difference between the two languages on that measure. When the author scored how fully the answers met the requirements, Bengali scored 5.0 percentage points lower on critical coverage and 9.3 points lower on strict task completion. Both gaps came from the tested Qwen3.5-9B and Gemma 4 12B models. Neither gap appeared for GPT-6.1 Sol in this study.</p>

<p lang="zh-CN">研究把 157 道配对任务分别写成英语、自然孟加拉语和以孟加拉语为主的英孟混用版本，在运行模型前确定必答信息，再区分漏答、答错和只答到一部分。母语者对 60 条回答做了盲评，与自动评分在关键要点上有较高的一致性，但孟加拉语信息单元评分的一致性未达到研究门槛。给多语言助手做验收时，可以沿用这种评分拆分，并按模型分别报告整题完成率。</p>

<p lang="en">The study used 157 matched tasks in English, natural Bengali, and Bengali with English code-switching. Roy defined the required information before running the models, then scored missing, incorrect, and partial answers separately. In a blind review of 60 responses, native-speaker ratings agreed closely with automated scores on critical units, but agreement on Bengali information-unit scores fell short of the study’s threshold. Teams evaluating multilingual assistants can use the same scoring distinctions and report complete-task success separately for each model.</p>
