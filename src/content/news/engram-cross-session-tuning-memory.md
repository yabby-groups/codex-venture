---
category: "agents"
summaryEn: "Engram checks whether past trials apply before scheduling new ones. On two advertising models, its authors report matching a 32-trial control with 47% fewer trials."
summaryZh: "Engram 在安排新试验前检查旧结果是否适用。作者报告，在两个广告模型上，它用少 47% 的试验达到无记忆对照组跑 32 次的结果。"
tags: ["engram", "agent-memory", "model-tuning"]
titleEn: "Engram checks old trials before spending a model’s tuning budget"
titleZh: "Engram 先查旧试验，再决定下一轮调参跑什么"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-11-29T17:32:10+08:00"
sources: [{"title": "Engram: Multi-Stage Memory for Agentic Tuning of Heterogeneous Models", "url": "https://arxiv.org/abs/2611.28356"}]
---
<p lang="zh-CN">Engram 会在调参 Agent 排定一次新试验前，检查类似方案是否已经试过，以及旧结果是否适用于当前模型。作者在 2026 年 11 月 24 日公告的 arXiv v2 摘要中报告，在两个广告模型上，Engram 达到无记忆对照组跑 32 次试验所得的结果，所需试验次数少了 47%。</p>

<p lang="en">Before a tuning agent schedules a trial, Engram checks whether a similar idea has been tried and whether the old result applies to the current model. In the v2 arXiv abstract announced on November 24, 2026, the authors report that on two advertising models, Engram matched the result of a 32-trial control without memory using 47% fewer trials.</p>

<p lang="zh-CN">Engram 把历史结果和当时的假设、试验理由关联起来，在会话开始、成批提出假设前、审查候选试验时分别查阅历史证据。这个做法可以落到调参日志里。写下为什么要试，把结果同模型架构、训练设置和推理预算关联起来，再在安排新试验时检查这些条件是否仍然适用。论文报告的试验次数降幅来自这两个广告模型。</p>

<p lang="en">Engram links past results to the hypotheses and rationale behind them. It consults that history at the start of a session, before generating a batch of hypotheses, and when reviewing proposed trials. A tuning log can put the idea to work by recording why a trial was run and tying the result to the architecture, training setup, and inference budget. Those details help determine whether an earlier result applies when scheduling the next trial. The reported reduction in trial count comes from the two advertising models in the study.</p>
