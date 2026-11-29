---
category: "models"
summaryEn: "BiDE-Mem retrieves evidence against each condition in a question. The study offers a way to tell whether a wrong answer came from missing records or from how the assistant used them."
summaryZh: "BiDE-Mem 按问题里的各项条件检索证据。研究给出了一个排查思路，帮助开发者定位错答出在记录没找齐，还是作答时没用好证据。"
tags: ["agent-memory", "retrieval", "evaluation"]
titleEn: "Why an assistant can retrieve the right memory and still answer incorrectly"
titleZh: "助手找到了相关记忆，为什么还是答错？"
editorial: {"score": 89, "tier": "featured", "audience": "core"}
published: "2026-11-29T12:35:04+08:00"
sources: [{"title": "From Memory Access to Evidence Sufficiency: Diagnosing and Addressing Demand--Evidence Misalignment", "url": "https://arxiv.org/abs/2611.32088"}]
---
<p lang="zh-CN">问助手「上次换到哪个方案，现在还在用吗」，只找回换方案那天的记录，仍然缺少回答当前状态的证据。Shiyao Liu 等人在 11 月 24 日提交的预印本里，用 MemPath 区分三种故障：记录没取到、取回的记录没覆盖问题的全部条件，或者回答阶段没用好手头的证据。</p>

<p lang="en">Ask an assistant, “Which plan did we switch to last time, and are we still on it?” The record of the switch gets you only halfway: you still need evidence of the current status. In a preprint submitted on November 24, Shiyao Liu and colleagues use MemPath to distinguish three failures: the system misses a record, the retrieved records leave part of the question unanswered, or the answer stage fails to use the evidence it has.</p>

<p lang="zh-CN">作者提出的 BiDE-Mem 把问题拆成事实、关系、时间和状态等条件，用这些条件引导检索，再把带来源的证据整理给作答模型。作者报告，该方法在 LoCoMo 上比 Mnemis 高 6.23 个百分点，在 LongMemEval 上的准确率为 91.80%。排查自己的助手时，可以把答错的问题逐项写下来，给每个条件配一条或几条返回记录。配不齐时回查检索和证据组织，配齐了仍答错就看作答阶段。<a href="https://arxiv.org/abs/2611.32088">arXiv 预印本</a></p>

<p lang="en">The authors’ BiDE-Mem method breaks questions into conditions involving facts, relationships, time, and state. It uses those conditions to guide retrieval, then organizes the evidence and its sources for the model that writes the answer. The authors report a 6.23-percentage-point gain over Mnemis on LoCoMo and 91.80% accuracy on LongMemEval. To debug your own assistant, list the conditions in a question it got wrong and match each one to the returned records. Gaps point you toward retrieval and evidence organization. If the records cover every condition, inspect how the answer was generated. <a href="https://arxiv.org/abs/2611.32088">arXiv preprint</a></p>
