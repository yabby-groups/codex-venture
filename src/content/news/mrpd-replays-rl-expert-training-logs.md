---
category: "models"
summaryEn: "A preprint proposes reusing training logs to consolidate reinforcement-learning experts without sampling again. The method depends on retaining the trajectories, their order, sampling probabilities, and rewards."
summaryZh: "一篇预印本提出复用训练日志，在无需重新采样的情况下整合强化学习专家。尝试这种回放需要保留轨迹、学习顺序、采样概率和奖励。"
tags: ["reinforcement-learning", "distillation", "post-training"]
titleEn: "MRPD consolidates RL experts by replaying their training logs"
titleZh: "MRPD 用旧训练轨迹整合强化学习专家"
editorial: {"score": 69, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T11:35:09+08:00"
sources: [{"title": "Replay, Don't Resample: Off-Policy Consolidation of Long-Horizon RL Experts", "url": "https://arxiv.org/abs/2611.24059"}]
---
<p lang="zh-CN">Zhenrui Yue 等人在 2026 年 11 月 25 日修订的 arXiv 预印本中报告，复用强化学习专家的训练轨迹，整合阶段无需重新采样，也无需调用环境或奖励模型，耗用的算力约为训练这些专家所用算力的七分之一。他们将这种方法称为多专家回放策略蒸馏（MRPD），并在推理、搜索和 SQL 三类长程任务上做了实验。 <a href="https://arxiv.org/abs/2611.24059">arXiv 预印本</a></p>

<p lang="en">In an arXiv preprint revised November 25, 2026, Zhenrui Yue and colleagues report that reusing reinforcement-learning experts’ training trajectories lets them consolidate the experts without fresh sampling or calls to environments or reward models. Consolidation used about one-seventh of the compute spent training those experts. The authors call the method multi-expert replay policy distillation (MRPD) and tested it on long-horizon reasoning, search, and SQL tasks. <a href="https://arxiv.org/abs/2611.24059">arXiv preprint</a></p>

<p lang="zh-CN">学生模型按专家当初的学习顺序回放轨迹，在这些轨迹上重算策略梯度，并在日志记录的序列前缀上蒸馏最终专家的输出分布。准备在下一轮训练后尝试回放的团队，可以提前保留轨迹、原始学习顺序、采样概率和奖励，并确保整合时仍能取得最终专家在这些前缀上的输出分布。 <a href="https://arxiv.org/abs/2611.24059">arXiv 预印本</a></p>

<p lang="en">The student replays trajectories in the experts’ original learning order, recomputes policy gradients on those trajectories, and distills the final experts’ output distributions at the logged prefixes. Teams planning to try replay after their next training run can retain the trajectories, their original learning order, sampling probabilities, and rewards, and make sure they can still obtain the final experts’ output distributions at those prefixes during consolidation. <a href="https://arxiv.org/abs/2611.24059">arXiv preprint</a></p>
