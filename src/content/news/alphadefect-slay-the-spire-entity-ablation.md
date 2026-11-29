---
category: "agents"
summaryEn: "AlphaDefect won 62% to 77% of held-out runs across six characters with greedy play at Ascension 10. In an ablation without card, relic, and enemy identities, it won zero runs."
summaryZh: "AlphaDefect 在最高难度的未见种子上，六个角色的贪心策略胜率为 62% 至 77%。去掉卡牌、遗物和敌人的身份表示后，消融实验里一局也没赢。"
tags: ["game-ai", "reinforcement-learning", "ablation"]
titleEn: "Slay the Spire 2 AI won zero runs without card, relic, and enemy identities"
titleZh: "拿掉卡牌、遗物和敌人的身份，《杀戮尖塔 2》AI 一局也没赢"
editorial: {"score": 79, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T19:15:28+08:00"
sources: [{"title": "AlphaDefect: Expert-Level AI for Slay the Spire 2", "url": "https://arxiv.org/abs/2611.31076"}]
---
<p lang="zh-CN">AlphaDefect 在《杀戮尖塔 2》最高难度 Ascension 10 的测试中，一旦拿掉卡牌、遗物和敌人的身份表示，就一局也没赢。完整系统在训练没用过的随机种子上，六个角色的贪心策略胜率为 62% 至 77%。结果来自作者在 2026 年 11 月两个游戏版本上的预印本报告。<a href="https://arxiv.org/abs/2611.31076">arXiv 预印本</a></p>

<p lang="en">AlphaDefect won zero runs in a Slay the Spire 2 ablation at the highest difficulty, Ascension 10, when the researchers removed the identities of cards, relics, and enemies from its inputs. With the full inputs and greedy play, win rates across six characters ranged from 62% to 77% on seeds held out from training. The authors report results from two November 2026 versions of the game. <a href="https://arxiv.org/abs/2611.31076">arXiv preprint</a></p>

<p lang="zh-CN">系统为每个角色训练一张负责战斗内外所有决策的网络，每个角色用了 13 亿至 67 亿次训练决策。输入除了实体身份和属性，还包括由引擎根据公开信息算出的后果。单独移除这些引擎信息，胜率下降 8.3 个百分点。做游戏 Agent 评估时，可以像这项实验一样分别移除实体身份和引擎派生信息，测量策略对两类输入各有多依赖。</p>

<p lang="en">The system trains one network per character to make every decision in and out of combat, using 1.3 billion to 6.7 billion training decisions per character. Alongside entity identities and attributes, it receives consequences computed by the game engine from public information. Removing those engine-computed inputs alone cut the win rate by 8.3 percentage points. Game-agent developers can use the same separate ablations to measure how much a policy depends on each input.</p>
