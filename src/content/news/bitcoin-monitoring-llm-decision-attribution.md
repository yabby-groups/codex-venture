---
category: "agents"
summaryEn: "An audit of a Bitcoin monitoring pipeline credits a wallet-score rule with about 94% of flag attribution. The same study found that a citation checker accepted clauses that did not apply."
summaryZh: "一项比特币交易监测审计发现，钱包分数规则获得约 94% 的标记归因。研究还发现，引用检查放过了不适用的监管条款。"
tags: ["llm-judges", "decision-attribution", "audit"]
titleEn: "A fixed rule gets most of the credit for flags in a Bitcoin monitoring audit"
titleZh: "这条比特币监测管线里，一条固定规则主导了标记"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T16:46:01+08:00"
sources: [{"title": "Who Makes the Decision? Auditing an Agentic LLM Pipeline for Illicit Cryptocurrency Transaction Monitoring", "url": "https://arxiv.org/abs/2611.29829"}]
---
<p lang="zh-CN">一条比特币交易监测管线会让大语言模型给出判断，实际标记在多大程度上由它决定？预印本作者在 Elliptic++ 数据集上追踪这条管线的决策后发现，按论文的归因方法，一条依据钱包分数强制标记的固定规则获得了约 94% 的标记归因。验证环节拦下了多数由模型裁判自行提出的标记。</p>

<p lang="en">How much does a language model actually contribute to flagging transactions when a Bitcoin monitoring pipeline asks it for a verdict? In an audit on the Elliptic++ dataset, the preprint’s authors found that a deterministic wallet-score override received about 94% of the credit for flags under their attribution method. A verification gate canceled most of the flags proposed by the LLM judge itself.</p>

<p lang="zh-CN">作者还发现，按字符串匹配检查引用，会放过与当前交易事实不相符的监管条款。这个结果来自所审计的管线。对使用规则引擎和模型裁判的团队，可以在每条审核轨迹里分别记下触发标记的组件、撤销标记的组件，以及引用条款适用于当前事实的依据。这样就能查清模型在哪些案例中真正改变了结果。</p>

<p lang="en">The authors also found that a substring-based citation check accepted regulatory clauses that did not apply to the transaction at hand. That finding comes from the audited pipeline. Teams using both rules and an LLM judge can record which component triggered a flag, which one canceled it, and what makes the cited clause applicable to the facts. The trace then shows where the model actually changed the outcome.</p>
