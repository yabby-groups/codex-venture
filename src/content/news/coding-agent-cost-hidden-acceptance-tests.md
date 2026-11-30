---
category: "coding"
summaryEn: "Puffin Coder's author reported bills of $0.031 and $0.469 for four small changes that passed the same hidden tests. Use that setup to measure the cost of your own verifiable tasks."
summaryZh: "Puffin Coder 作者报告，四个小改动通过了同一组隐藏测试，两组账单分别为 0.031 和 0.469 美元。这个对照适合用来设计自己的小任务成本测试。"
tags: ["coding-agents", "model-routing", "acceptance-tests", "cost"]
titleEn: "Four small coding tasks passed on a 3-cent bill without model escalation"
titleZh: "四个小改动通过隐藏测试，低价组花了 3 美分，一次也没升级模型"
type: "workflows"
version: "Puffin Coder's four-task benchmark, published November 29, 2026"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-30T12:04:23+08:00"
sources: [{"title": "I benchmarked my coding agent against Claude Sonnet on every step: $0.03 vs $0.47", "url": "https://dev.to/puffincoder/i-benchmarked-my-coding-agent-against-claude-sonnet-on-every-step-003-vs-047-21jk"}]
---
<p lang="zh-CN">Puffin Coder 的两个测试组都通过了隐藏测试。项目作者报告，在一个小型待办应用的四项改动上，低价优先组的 OpenRouter 账单合计为 0.031 美元，全程使用 Claude Sonnet 5.5 的一组为 0.469 美元。低价组的每一步实际都由 Qwen3 Coder Next 完成，四项任务均未触发升级。 <a href="https://dev.to/puffincoder/i-benchmarked-my-coding-agent-against-claude-sonnet-on-every-step-003-vs-047-21jk">Puffin Coder 的测试记录</a></p>

<p lang="en">Both Puffin Coder test groups passed the hidden tests. For four changes to a small to-do app, the project author reported a total OpenRouter bill of $0.031 for the low-cost-first setup and $0.469 for the setup that used Claude Sonnet 5.5 throughout. Qwen3 Coder Next handled every step in the low-cost group, and none of the four tasks triggered escalation. <a href="https://dev.to/puffincoder/i-benchmarked-my-coding-agent-against-claude-sonnet-on-every-step-003-vs-047-21jk">Puffin Coder's test report</a></p>

<p lang="zh-CN">给自己的 Agent 定低价默认档时，挑几项有独立验收条件的小改动，例如修一个字符串处理函数，或让深色模式在页面重载后保留。让两组从同一份代码出发，使用相同的任务说明、工具和 Agent 循环，只改模型设置。验收测试留到 Agent 交付后再跑，逐题记下是否通过、步骤数、实付费用和实际调用的模型。</p>

<p lang="en">To choose a low-cost default for your own agent, pick a few small changes with independent acceptance tests, such as fixing a string helper or making dark mode persist across reloads. Give both groups the same starting code, task instructions, tools, and agent loop, and vary only the model configuration. Run the acceptance tests after each agent hands over its work. For each task, record the outcome, step count, actual cost, and which models ran.</p>

<p lang="zh-CN">费用和步骤数值得一起看。作者报告，输入校验那一题低价组用了 13 步，Sonnet 组用了 5 步，账单分别为 0.013 和 0.094 美元。这个四题自测能为同类小改动提供对照。要评估升级策略，还需要能触发升级的任务，逐题记录升级前的失败、升级后的验收结果和全程费用。</p>

<p lang="en">Read cost alongside step count. On the input-validation task, the author reported 13 steps for the low-cost setup and five for Sonnet, with bills of $0.013 and $0.094 respectively. This four-task developer-run comparison is a reference point for similarly small changes. Evaluating escalation takes tasks that actually trigger it, with a record of the failure before escalation, the acceptance result afterward, and the full cost.</p>
