---
category: "models"
summaryEn: "Training pushed Qwen3-4B to an 81% win rate against Gemma-3-27B in familiar games. It reached 54% across three games held out of training."
summaryZh: "Qwen3-4B 训练后对阵 Gemma-3-27B，在练过的游戏里胜率达到 81%，在另外三款留出的游戏里达到 54%。"
tags: ["qwen3", "reinforcement-learning", "multi-agent-evaluation"]
titleEn: "Qwen3-4B learned to beat a 27B opponent. How much carried over to new games?"
titleZh: "4B 模型练过三款游戏后打赢了 27B 对手，换游戏还剩多少优势？"
editorial: {"score": 76, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T12:15:58+08:00"
sources: [{"title": "Exploring Multi-Player Social Games as Verifiable Training Grounds for Large Language Models", "url": "https://arxiv.org/abs/2611.31821"}]
---
<p lang="zh-CN">Qwen3-4B 对阵 Gemma-3-27B，在三款练过的社交游戏里，胜率从 33% 升到 81%。换成另外三款留出的游戏，胜率从 39% 升到 54%。这是 Keyu He、Michael Li、Jiarui Liu、Mingqian Zheng、Koichi Onoue、Tongshuang Wu 和 Maarten Sap 于 2026 年 11 月 24 日提交的预印本报告的结果。</p>

<p lang="en">Against Gemma-3-27B, Qwen3-4B’s win rate rose from 33% to 81% across three social games it trained on. Across three held-out games, it rose from 39% to 54%. The results come from a preprint submitted on November 24, 2026, by Keyu He, Michael Li, Jiarui Liu, Mingqian Zheng, Koichi Onoue, Tongshuang Wu, and Maarten Sap.</p>

<p lang="zh-CN">研究先做监督微调，再用游戏规则能判定的输赢作为强化学习奖励。玩家仍要通过开放式对话分享信息、推断隐藏身份或协调投票。同一研究里，提示等上下文策略带来的胜率提升约为 6 个百分点。对做多人协作评测的团队，留出整款游戏是一种检验迁移的方法。这里测到的是三款新游戏上的 15 个百分点提升。</p>

<p lang="en">The study combined supervised fine-tuning with reinforcement learning that used rule-determined game outcomes as rewards. Players still had to share information, infer hidden roles, or coordinate votes through open-ended conversation. In the same study, in-context strategies such as prompting improved win rates by about six percentage points. For teams evaluating multi-agent coordination, holding out entire games gives a way to measure transfer. Here, the gain across three unseen games was 15 percentage points.</p>
