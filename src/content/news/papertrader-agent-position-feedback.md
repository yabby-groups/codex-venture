---
category: "open-source"
summaryEn: "In this local A-share paper-trading environment, an agent can buy, sell, or wait across trading days. The dashboard lets you follow a position from proposal and rule checks to execution and closing feedback."
summaryZh: "这个本地 A 股模拟环境让 Agent 在真实交易日选择买入、卖出或观望。看板可以沿一轮持仓追踪交易提案、纪律检查、成交和最终的策略反馈。"
tags: ["papertrader", "agents", "paper-trading"]
titleEn: "Papertrader uses fully closed positions to update an agent’s strategy preferences"
titleZh: "Papertrader 等模拟持仓全部卖出，再调整 Agent 的策略偏好"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-02T06:00:56+08:00"
sources: [{"title": "SA-Augran/Papertrader", "url": "https://github.com/SA-Augran/Papertrader"}]
---
<p lang="zh-CN">Papertrader 把反馈放在一轮持仓全部卖出之后。按项目 README 的描述，系统会把扣除费用的模拟盈亏归给当初的开仓策略，再据此更新后续选择策略的偏好。要观察一次决策怎样影响下一次，可以从这笔完整平仓的记录看起。</p>

<p lang="en">Papertrader waits until a position is fully closed to feed back its result. According to the project README, it credits the simulated profit or loss after fees to the strategy that opened the position, then updates which strategies it favors in future decisions. A fully closed position is where you can see how one decision feeds into the next.</p>

<p lang="zh-CN">这个 MIT 许可的本地 A 股模拟环境面向已有个人 Agent 的用户。账户使用模拟资金，按真实交易日运行，Agent 可以选择买入、卖出或观望。README 介绍的本地看板可以沿一轮持仓查看决策提案、交易纪律检查和成交结果，再回到完整平仓的记录看反馈归给了哪个策略。</p>

<p lang="en">The MIT-licensed project gives an existing personal agent a local environment for simulated trading in Chinese A-shares. It uses simulated funds and follows market trading days, with buy, sell, and wait as possible decisions. The README describes a local dashboard where you can follow a position through proposals, checks against trading rules, and fills, then see which strategy receives the feedback at closing.</p>

<p lang="zh-CN">本文依据项目文档整理，编辑部未运行该环境。<a href="https://github.com/SA-Augran/Papertrader">Papertrader 官方仓库</a></p>

<p lang="en">This report draws on the project documentation. We did not run the environment. <a href="https://github.com/SA-Augran/Papertrader">Official Papertrader repository</a></p>
