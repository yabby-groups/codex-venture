---
category: "coding"
summaryEn: "A bounty hunter’s account offers a practical starting point for deciding what a persistent agent can do alone and when it must wait for approval."
summaryZh: "一位赏金猎人的自述提供了一份授权清单：让长期运行的代理负责发现和记录，把领取、账户及资金操作留给人批准。"
tags: ["agents", "automation", "permissions"]
titleEn: "Let an agent find bounties while you approve the actions"
titleZh: "让代理寻找赏金，把操作决定留给自己"
blocks: [{"kind": "notice", "text": {"en": "Adapt these rules to the tools and accounts your agent can access; the source does not document a technical enforcement mechanism.", "zh": "请根据代理实际能访问的工具和账户调整规则；原文没有说明技术层面的强制执行机制。"}, "title": {"en": "Scope", "zh": "适用边界"}}, {"kind": "notice", "text": {"en": "Input: bounty opportunities to screen.\nFind and report opportunities. Skip any bounty that charges an entry fee. Never claim a reward without my explicit approval, regardless of its value. Ask before following accounts. Wait for my approval before creating a wallet, making a transaction, creating an account on my behalf, signing anything, or spending money. Limit posts from the single X account to one or two per day in total across all platforms where you work; keep the content natural and do not engage in follow-for-follow farming. After each successful submission, save and report the claim code, bounty name, prize and deadline.\nOutput: an opportunity report; after each successful submission, a record containing the claim code, bounty name, prize and deadline.", "zh": "输入：待筛选的赏金信息。\n查找并报告机会；遇到收取报名费的项目直接跳过。无论奖励金额多少，领取前都必须获得我的明确批准。关注账号前先询问；创建钱包、交易、代我创建账户、签署任何内容或花钱前，等待我的批准。通过同一个 X 账号发布的内容，在你工作的所有平台上合计每天最多一到两条；内容应自然，不参与互相关注刷量。每次成功提交后，保存并报告领取代码、赏金名称、奖励和截止日期。\n输出：机会报告；每次成功提交后，输出包含领取代码、赏金名称、奖励和截止日期的记录。"}, "title": {"en": "Copyable agent instruction", "zh": "可复制的代理指令"}}]
type: "workflows"
version: "2026-12-26 author account"
verified: "2026-12-28"
status: "current"
tested: false
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-28T00:00:52+08:00"
sources: [{"title": "One phone, one AI agent, and a $0.09 scoreboard: my bounty-hunting rulebook", "url": "https://dev.to/samar_kendi/one-phone-one-ai-agent-and-a-009-scoreboard-my-bounty-hunting-rulebook-11dj"}]
---
<p lang="zh-CN">让代理持续寻找机会，可以先把“发现”和“执行”分开：代理负责搜索、报告和保存记录，领取奖励、关注账号或动用资金则停下来等人批准。赏金猎人 Samar Kendi 在<a href="https://dev.to/samar_kendi/one-phone-one-ai-agent-and-a-009-scoreboard-my-bounty-hunting-rulebook-11dj">自己的工作流记录</a>中描述了这套规则：他用 Android 手机与运行在云端的代理协作，并称这套安排有意牺牲了一些速度。</p>

<p lang="en">A continuously running agent can look for opportunities while leaving consequential actions to its owner. In <a href="https://dev.to/samar_kendi/one-phone-one-ai-agent-and-a-009-scoreboard-my-bounty-hunting-rulebook-11dj">his account of a bounty-hunting workflow</a>, Samar Kendi describes using an Android phone with a cloud-based agent that searches and reports, then waits for approval before actions such as claiming rewards, following accounts or spending money. He says the rules deliberately cost him some speed.</p>

<p lang="zh-CN">下面的指令把作者的规则整理成可修改的清单：输入是待筛选的赏金信息，输出是机会报告；成功提交后，再记录领取代码、赏金名称、奖励和截止日期。原文是作者自述，并披露代理协助撰稿；材料没有说明这些规则是否由工具权限强制执行。</p>

<p lang="en">The instruction below adapts the author’s rules into a checklist: supply bounty opportunities for screening and request an opportunity report, followed by a record of the claim code, bounty name, prize and deadline after each successful submission. This is the author’s account, and he discloses that the agent helped write it; the supplied material does not say whether tool permissions technically enforce the rules.</p>
