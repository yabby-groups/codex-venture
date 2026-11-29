---
category: "coding"
summaryEn: "In SWE-Proof’s evaluation, nearly a third of test-passing patches had formal counterexamples. A correct specification improved Claude Opus 4.8’s resolution rate, while an agent-written specification did not improve on the unaided baseline."
summaryZh: "SWE-Proof 的评估发现，近三分之一通过测试的补丁仍有形式反例。提供正确规格能提高 Claude Opus 4.8 的解决率，让 Agent 自写规格则未超过无辅助基线。"
tags: ["formal-verification", "coding-agents", "benchmarks"]
titleEn: "SWE-Proof finds counterexamples in patches that pass their tests"
titleZh: "测试全绿后，SWE-Proof 仍在补丁中找到反例"
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-11-29T13:46:03+08:00"
sources: [{"title": "SWE-Proof: Can Language Models Resolve Real-World Issues with Machine-Checked Proofs?", "url": "https://arxiv.org/abs/2609.21190"}]
---
<p lang="zh-CN">在 George Ma 等人的 SWE-Proof 预印本 v3 中，Claude Opus 4.8 提交的补丁里，近三分之一通过测试的补丁仍能找到违反形式规格的反例。研究者提供正确的形式规格后，任务解决率从 85% 升到 95%。让 Agent 自己编写规格时，解决率没有超过无辅助基线。</p>

<p lang="en">In version 3 of the SWE-Proof preprint by George Ma and colleagues, nearly a third of Claude Opus 4.8’s test-passing patches still had a counterexample to the formal specification. Giving the model a correct formal specification raised the task resolution rate from 85% to 95%. Having the agent write its own specification yielded no improvement over the unaided baseline.</p>

<p lang="zh-CN">SWE-Proof 从 SWE-bench Verified 构建了 500 道任务，用形式规格描述新增代码应有的行为，并用公理概括它调用的现有函数。机器检查的结论因此取决于规格写了什么、对依赖作了哪些假设。维护者可以从一条容易产生歧义的契约入手，例如先明确空输入应当返回空结果还是报错，再交给机器检查实现是否符合约定。</p>

<p lang="en">SWE-Proof builds 500 tasks from SWE-bench Verified. Formal specifications describe the expected behavior of the new code, and axioms summarize the existing functions it calls. A machine check therefore depends on what the specification covers and what it assumes about dependencies. A maintainer can start with one ambiguous contract, such as whether an empty input should return an empty result or raise an error, then ask a machine checker whether the implementation follows it.</p>
