---
category: "agents"
summaryEn: "In a 3D RPG demonstration, Buddy explored without a walkthrough. The authors converted successful action traces into scripts for regression testing."
summaryZh: "Buddy 在一个 3D RPG 中无攻略探索。研究者把成功的操作轨迹转成分层任务脚本，用于回归测试。"
tags: ["game-playtesting", "regression-testing", "buddy"]
titleEn: "Buddy turns a successful game playthrough into a regression test script"
titleZh: "Buddy 把智能体走通的游戏任务变成回归测试脚本"
editorial: {"score": 72, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T02:45:23+08:00"
sources: [{"title": "Off-the-Shelf Autonomous Agents for Game Playtesting", "url": "https://arxiv.org/abs/2611.31570"}]
---
<p lang="zh-CN">Buddy 的作者在 11 月 25 日公告的预印本里演示了如何把一次成功的游戏探索变成回归测试脚本。智能体用现成语言模型在一个此前未见过的 3D 角色扮演游戏中探索，靠每步操作后的反馈完成多步目标。实验没有提供书面攻略，也没有为此训练模型。<a href="https://arxiv.org/abs/2611.31570">arXiv 预印本</a></p>

<p lang="en">In a preprint announced on November 25, Buddy’s authors demonstrate how a successful playthrough can become a regression test script. An agent powered by off-the-shelf language models explored a previously unseen 3D role-playing game, using feedback from its actions to complete a multistep objective. The experiment used no written walkthrough or task-specific model training. <a href="https://arxiv.org/abs/2611.31570">arXiv preprint</a></p>

<p lang="zh-CN">作者用分层任务网络把成功轨迹转成脚本。对每次更新都要手动重跑任务线的小团队，一项适合试点的用例是选一段必须经过多步操作的任务，先定义可检查的完成条件，再把探索成功的路径整理成脚本，用它检查后续版本是否还能走通。摘要报告的是单个游戏中的演示，项目仍需在自己的关卡和版本上验证脚本能否稳定重跑。</p>

<p lang="en">The authors converted successful traces into scripts structured as hierarchical task networks. For a small team that manually reruns a quest after each update, a starting point is to choose one multistep objective, define a completion condition the test can check, and turn a successful route into a script to run on later builds. The abstract describes a demonstration in one game. Teams would still need to verify that the script runs reliably on their own levels and builds.</p>
