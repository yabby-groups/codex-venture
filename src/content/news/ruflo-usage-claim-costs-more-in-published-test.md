---
category: "coding"
summaryEn: "A published comparison found Ruflo and its swarm mode used more Claude Code usage than the plain setup, though the swarm caught one additional bug."
summaryZh: "公开对照测试发现，Ruflo 及其 swarm 模式比普通 Claude Code 消耗更多用量，但 swarm 多发现了一个 bug。"
tags: ["claude-code", "ruflo", "multi-agent", "coding"]
titleEn: "Ruflo’s 250% Usage Claim Costs More in a Published Test"
titleZh: "Ruflo 的“省 250% 用量”宣传在测试中反而更贵"
blocks: [{"kind": "notice", "text": {"en": "The comparison comes from the author's published test; it does not establish results for every repository or Claude Code workload.", "zh": "对比数据来自作者公开测试，不能代表所有仓库或 Claude Code 工作负载。"}, "title": {"en": "Evidence boundary", "zh": "证据边界"}}, {"kind": "notice", "text": {"en": "The author reported that Ruflo's swarm caught one bug, while all tested configurations completed the assigned work.", "zh": "作者报告称 Ruflo 的 swarm 发现了一个 bug，三种配置都完成了指定任务。"}, "title": {"en": "What the test found", "zh": "测试发现"}}]
type: "stories"
version: "2026-12-24 test report"
verified: "2026-12-24"
status: "current"
tested: false
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-12-24T20:05:04+08:00"
sources: [{"title": "I Tested Ruflo's 250% Claude Code Claim: It Used More, Not Less", "url": "https://pawelmiech.com/ai/claude-code/llm/fact-check/2026/12/24/ruflo-250-percent-claude-code-claim.html"}]
---
<p lang="zh-CN">Ruflo 的“让 Claude Code 用量延长 250%”宣传，在一项公开对照测试中没有兑现。作者用普通 Claude Code、启用 Ruflo 和启用 swarm 完成同一组工作：Ruflo 版本消耗约 1.4 倍用量，swarm 版本约 3.1 倍；三者都完成任务。swarm 确实抓到一个普通运行漏掉的 bug，但质量收益伴随着额外成本。</p>

<p lang="en">Ruflo’s claim that it can stretch Claude Code usage by 250% did not hold up in a published comparison. The author ran the same work with plain Claude Code, Ruflo enabled, and Ruflo’s swarm mode: Ruflo used about 1.4 times as much usage, while the swarm used about 3.1 times as much. All three completed the work. The swarm did catch a bug that the plain run missed, but that quality gain came with a higher bill.</p>

<p lang="zh-CN">测试还显示，Ruflo 在 Claude Code 之上增加了代理描述、钩子、记忆数据库和额外工具，把可用工具数从 26 个增至 498 个。对开发者而言，决策点不是“是否自动省额度”，而是某项任务的缺陷代价是否高到足以支付更多 token。低风险、可复核的工作更适合先用基础配置；只有在错误代价较高且能人工检查结果时，swarm 的额外覆盖才可能合理。</p>

<p lang="en">The test also found that Ruflo adds agent descriptions, hooks, a memory database, and extra tools on top of Claude Code, increasing the tool count from 26 to 498. The practical decision is therefore whether a task’s defect cost justifies more tokens, rather than assuming orchestration saves quota. Low-risk work that is easy to review can start with the base setup; swarm mode is easier to justify when missed defects are expensive and the output will still be checked by a person.</p>
