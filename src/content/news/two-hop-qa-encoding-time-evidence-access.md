---
category: "models"
summaryEn: "An attention-mask experiment held the evidence and answer-time access fixed. Two-hop QA scores still fell when workers encoded their material in isolation."
summaryZh: "一项注意力掩码实验固定了证据和作答权限。工作单元各自隔离编码时，两跳问答的分数仍然下降。"
tags: ["multi-agent-systems", "kv-cache", "question-answering"]
titleEn: "Splitting evidence during encoding can hurt two-hop QA"
titleZh: "证据一页没少，分开编码仍会拉低两跳问答得分"
editorial: {"score": 80, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T19:03:19+08:00"
sources: [{"title": "Beyond Evidence Coverage: Encoding-Time Access in Multi-Agent Systems", "url": "https://arxiv.org/abs/2611.29107"}]
---
<p lang="zh-CN">两跳问答的证据在作答时仍然齐全，分开编码却能拉低得分。预印本作者在三款冻结模型上用注意力掩码模拟两个工作单元，固定输入 token、位置和作答时的访问权限。在第一个资料布局种子下，相比共同编码，隔离编码使 MuSiQue-Ans 和 HotpotQA 的跨模型平均 F1 分别下降 5.6 和 6.8 点。</p>

<p lang="en">Splitting evidence during encoding lowered two-hop question-answering scores even though the model could still access all the evidence when answering. The preprint authors used attention masks to simulate two workers across three frozen models while holding input tokens, positions, and answer-time access fixed. For the first data-layout seed, isolated encoding lowered mean F1 across models by 5.6 points on MuSiQue-Ans and 6.8 on HotpotQA compared with joint encoding.</p>

<p lang="zh-CN">在同一布局下，编码时开放前一单元的支撑段落，较隔离编码分别提高了 7.6 和 6.7 点 F1。开放等量的非支撑文本则没有可检测的平均增益。研究用已知标签选出支撑段落，因此实际系统能否选对段落仍待验证。评估共享缓存或分段编码时，可以固定检索结果，再加一组共同编码的对照，检验差距是否在编码阶段就出现了。</p>

<p lang="en">In the same layout, exposing the earlier worker’s supporting paragraph during encoding improved F1 by 7.6 and 6.7 points over isolated encoding. Giving access to an equal number of non-supporting tokens produced no detectable average gain. The study used known labels to pick the supporting paragraphs, leaving open how well a production system could select them. Teams evaluating shared caches or segmented encoding can hold retrieval results fixed and add a joint-encoding control to check whether a gap emerges during encoding.</p>
