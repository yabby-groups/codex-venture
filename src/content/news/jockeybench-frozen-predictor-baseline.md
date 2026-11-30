---
category: "agents"
summaryEn: "JockeyBench pairs adaptive predictors with frozen copies to measure the effect of updates. Revisions helped some weaker predictors, while the two highest-ranked models kept their original predictors."
summaryZh: "JockeyBench 用冻结初版来衡量在线更新的收益。部分较弱的预测器从更新中获益，排名前两位的模型则全程沿用了初版。"
tags: ["forecasting", "agent-evaluation", "online-updates"]
titleEn: "JockeyBench’s top two models stuck with their initial predictors"
titleZh: "JockeyBench 前两名全程沿用初版预测器"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-11-30T15:33:46+08:00"
sources: [{"title": "JockeyBench: The Racing Analyst's Last Exam", "url": "https://arxiv.org/abs/2610.19589"}]
---
<p lang="zh-CN">JockeyBench 排名前两位的模型在整轮评测中都保留了初始预测器。Zhongwei Xie 等人在 2026 年 11 月 23 日修订的预印本 v2 中报告，更新能缓解一些较弱预测器的过度自信，受噪声驱动的更新也会拖累表现。</p>

<p lang="en">The two highest-ranked models in JockeyBench kept their initial predictors throughout the evaluation. In the second version of the preprint, revised on November 23, 2026, Zhongwei Xie and colleagues report that updates helped some weaker predictors curb overconfidence. Updates driven by noisy outcomes sometimes hurt performance.</p>

<p lang="zh-CN">这项评测用 12 年的日本赛马记录做历史回放，在 324 场比赛上评估了 29 个模型。智能体获取证据要计成本，并在赛果揭晓前锁定概率预测。每个能更新预测代码的智能体都有一份冻结的初始预测器作对照。团队决定是否开启在线更新时，可以沿用这个设计，让两版从同一预测器起步，按相同时间顺序回放，再比较预测质量和取证成本。</p>

<p lang="en">The benchmark draws on 12 years of Japanese horse-racing records and evaluates 29 models across 324 races. Agents pay to gather evidence and commit to probability forecasts before results are revealed. Each agent that can revise its prediction code is paired with a frozen copy of its initial predictor. Teams deciding whether to enable online updates can use the same design, starting both versions from the same predictor and replaying events in the same order before comparing forecast quality and evidence costs.</p>
