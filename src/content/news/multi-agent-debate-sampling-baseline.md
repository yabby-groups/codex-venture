---
category: "agents"
summaryEn: "A review of nine studies found that 53 of 123 wins over a single greedy answer disappeared or reversed against a sampling baseline."
summaryZh: "一项覆盖 9 篇研究的复查发现，123 个胜过单次贪心生成的对照中，有 53 个在换用采样基线后优势归零或反转。"
tags: ["multi-agent", "evaluation", "test-time-compute"]
titleEn: "Does multi-agent debate still win when the baseline gets more tries?"
titleZh: "让基线也多试几次，多 Agent 辩论还能赢吗？"
editorial: {"score": 90, "tier": "lead", "audience": "core"}
published: "2026-11-29T19:15:28+08:00"
sources: [{"title": "PACE: More Agents, More Samples, or More Thinking? Untangling Coordination, Ensembling, and Test-Time Compute in Multi-Agent LLMs", "url": "https://arxiv.org/abs/2611.17610"}]
---
<p lang="zh-CN">PACE 预印本的作者复查了 9 项多 Agent 研究。在 123 个优于单次贪心生成的成对比较中，改用采样基线后，有 53 个优势归零或反转。对准备给问答系统加辩论或评审角色的团队，这个差异关系到是否值得为多轮通信付出额外成本。<a href="https://arxiv.org/abs/2611.17610">arXiv 预印本</a></p>

<p lang="en">The authors of the PACE preprint audited nine multi-agent studies. Of 123 paired comparisons that beat a single greedy generation, 53 lost their advantage or fell behind once the baseline used sampling. For teams adding debate or reviewer roles to a question-answering system, that difference matters when deciding whether extra rounds of communication are worth the cost. <a href="https://arxiv.org/abs/2611.17610">arXiv preprint</a></p>

<p lang="zh-CN">作者还用一个开放权重模型做了受控实验。在 MMLU-Pro 上，辩论没有超过等 token 预算下独立采样再汇总答案的自洽基线。评估自己的工作流时，可以让同一个模型在相同总 token 预算内独立解题多次并汇总答案，再与多角色方案比较正确率，另外记录串行步骤带来的等待时间。</p>

<p lang="en">In a controlled MMLU-Pro experiment with one open-weight model, debate failed to beat an equal-token self-consistency baseline that sampled independently and combined the answers. In your own evaluation, give the same model the same total token budget to solve the problem independently several times and aggregate its answers. Compare accuracy with the multi-role setup and track the time spent waiting for sequential steps.</p>
