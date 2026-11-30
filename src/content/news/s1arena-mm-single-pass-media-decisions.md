---
category: "models"
summaryEn: "S1Arena-MM compares single-pass and language models on fixed-choice media tasks. Its paired video results also show why probability quality belongs in model selection when scores trigger human review."
summaryZh: "S1Arena-MM 在固定选项的媒体任务中比较了单次前向模型与语言模型。视频配对结果给出了一个选型指标：用概率决定是否转人工时，可以同时比较 Brier 分数。"
tags: ["s1arena-mm"]
titleEn: "The top single-pass model leads on S1Arena-MM’s static image tasks"
titleZh: "S1Arena-MM 静态图像任务中，最佳单次前向模型领先"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-11-30T14:45:43+08:00"
sources: [{"title": "S1Arena-MM: Which Multimodal Decisions Can Be Left to System 1?", "url": "https://arxiv.org/abs/2611.29773"}]
---
<p lang="zh-CN">S1Arena-MM 的静态图像任务中，表现最好的单次前向模型比表现最好的多模态语言模型高 4.9 个百分点。在静态视频和音频任务上，两类最佳模型的差距都在 1 个百分点内。Lang Lin 等人在 11 月 22 日提交的预印本中比较了 33 个开放模型，单次前向模型直接输出固定选项的概率，语言模型则取答案 token 的概率。</p>

<p lang="en">On S1Arena-MM’s static image tasks, the best single-pass model scored 4.9 percentage points above the best multimodal language model. On static video and audio tasks, the top models in the two groups were within one percentage point of each other. In their November 22 preprint, Lang Lin and colleagues compared 33 open models. The single-pass models returned probabilities over fixed options directly, while the benchmark read probabilities from the language models’ answer tokens.</p>

<p lang="zh-CN">视频任务还有一组与分流阈值有关的结果。12 组配对比较中，有 10 组经过决策后训练的单次前向模型比各自的基础语言模型取得了更低的 Brier 分数。这个分数衡量预测概率与实际结果之间的平方误差。做内容审核或媒体分流时，可以在自有验证集上把单次前向模型纳入候选，同时看准确率、Brier 分数，以及候选阈值下有多少样本转人工、有多少错误被自动放行。</p>

<p lang="en">The video results also offer a useful comparison for teams setting review thresholds. In 10 of 12 matched pairs, the decision-post-trained single-pass model had a lower Brier score than the language model it was trained from. The score measures squared error between predicted probabilities and observed outcomes. For moderation or media routing, add a single-pass baseline to your own validation set. Compare accuracy and Brier score, then check how many cases each candidate threshold sends to human review and how many mistakes it lets through.</p>
