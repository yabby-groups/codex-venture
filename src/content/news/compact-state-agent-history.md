---
category: "agents"
summaryEn: "Inspectable update rules cut the input agents needed on two interactive benchmarks while keeping task success close to the reference agent’s."
summaryZh: "研究者用可检查的规则决定交互历史里哪些信息该保留、更新或丢弃，在两个基准上减少了输入量，任务成功率仍接近参考 Agent。"
tags: ["agents", "context", "evaluation"]
titleEn: "Compact state rules cut average agent input by up to 71% on ALFWorld"
titleZh: "用状态规则压缩交互历史，Agent 在 ALFWorld 上的平均输入最多减少 71%"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-29T03:15:34+08:00"
sources: [{"title": "Learning Compact State Abstractions for LLM Agents", "url": "https://arxiv.org/abs/2611.31800"}]
---
<p lang="zh-CN">每做一步就重读整段交互历史，是 Agent 上下文越跑越长的一个原因。一篇预印本把历史压缩成由确定性程序逐步更新的状态。作者报告，在 ALFWorld 和 ScienceWorld 中，决策模型的平均输入分别最多减少 71% 和 57%，任务成功率仍接近参考 Agent。</p>

<p lang="en">An agent’s context grows when it rereads the full interaction history at every step. A preprint compresses that history into a state updated step by step by a deterministic program. The authors report reductions of up to 71% in average input to the decision-making model on ALFWorld and 57% on ScienceWorld, with task success close to that of the reference agent.</p>

<p lang="zh-CN">研究用语言模型引导遗传算法搜索状态更新规则，产出的程序可以直接查看，能看清每次交互后哪些信息被保留、更新或丢弃。如果工作流已有明确的状态字段，可以先为打算压缩的字段写出更新和丢弃规则，再用同一批任务同时比较输入量和成功率。论文的数据来自两个交互基准，自己的任务需要另测。<a href="https://arxiv.org/abs/2611.31800">arXiv 预印本</a></p>

<p lang="en">The researchers use a language model to guide a genetic search for update rules. The resulting programs can be inspected to see what gets kept, updated, or dropped after each interaction. If a workflow already has explicit state fields, start by writing rules for when to update or drop them, then compare input size and successful completion on the same tasks. The paper reports results from two interactive benchmarks, so other tasks need their own evaluation. <a href="https://arxiv.org/abs/2611.31800">arXiv preprint</a></p>
