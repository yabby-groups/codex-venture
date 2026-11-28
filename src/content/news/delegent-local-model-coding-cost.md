---
category: "coding"
summaryEn: "Delegent hands code investigation and test runs to a laptop-sized model while keeping core edits with the lead model. Its authors report 66% lower frontier-model spending in their coding evaluation."
summaryZh: "Delegent 把查代码和跑测试交给笔记本可运行的小模型，核心修改仍由主模型负责。作者报告，编码评测中的前沿模型调用费用下降了 66%。"
tags: ["claude-code", "local-models", "agent-costs"]
titleEn: "Delegent cut frontier-model coding costs by 66% in its evaluation"
titleZh: "Delegent 编码评测：本地 2B 模型让前沿模型调用费下降 66%"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-29T03:15:34+08:00"
sources: [{"title": "Delegent: A Multi-Agent Harness That Reduces Cost without Sacrificing Performance", "url": "https://arxiv.org/abs/2611.33098"}]
---
<p lang="zh-CN">在基于 Claude Code 的 Delegent 实验中，主模型负责整项任务，把目标明确的代码调查和测试执行交给小模型。作者报告，在长程编码评测中，使用一款可在笔记本上运行的 2B 模型，前沿模型调用成本降低了 66%。这个比例只覆盖前沿模型调用，不包括本地推理开销。</p>

<p lang="en">In the Claude Code–based Delegent experiment, the lead model owned the overall task and handed focused code investigation and test execution to a smaller model. The authors report that a 2B model small enough to run on a laptop cut frontier-model spending by 66% in their long-horizon coding evaluation. That figure covers frontier-model calls alone and excludes local inference costs.</p>

<p lang="zh-CN">作者把大部分节省归因于一条简短指令，它把核心编码工作留给主模型。团队可以从两个边界清楚的任务试起，例如查找某段逻辑的调用位置，或运行指定测试并回报失败项。用同一批任务对照主模型独自执行时的调用费用和完成质量，再把本地推理开销算进去。<a href="https://arxiv.org/abs/2611.33098">arXiv 预印本</a></p>

<p lang="en">The authors attribute most of the savings to a short instruction that keeps core coding work with the lead model. A team could start with two well-scoped jobs, such as finding where a piece of code is called or running specified tests and reporting failures. Compare API spending and task quality against the lead model working alone on the same tasks, then account for local inference costs. <a href="https://arxiv.org/abs/2611.33098">arXiv preprint</a></p>
