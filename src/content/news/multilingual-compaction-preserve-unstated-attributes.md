---
category: "models"
summaryEn: "A preprint traces how Spanish inflection can turn an unstated attribute into an apparent fact in a handover note. Checking the note before discarding the original improved results on five models."
summaryZh: "一篇预印本发现，西语词形可能把用户没说的属性写成交接笔记里的事实。在移除原文前加一道核验，五个受测模型的结果均有改善。"
tags: ["multilingual", "context-compaction", "agent-handover"]
titleEn: "How a Spanish summary can assign a gender the user never stated"
titleZh: "一句「我累坏了」压缩成西语后，助手怎么就认定了用户的性别？"
editorial: {"score": 89, "tier": "featured", "audience": "core"}
published: "2026-11-29T12:15:58+08:00"
sources: [{"title": "Provenance Loss and Repair in Multilingual Compaction", "url": "https://arxiv.org/abs/2611.31668"}]
---
<p lang="zh-CN">用户只说了 “I’m exhausted”。如果助手把旧对话压缩成西语笔记，写下 agotado，这条笔记就可能与一条明确交代了男性身份的消息留下的笔记一样。等原文移出上下文，后续助手便无法从这个词判断，性别信息究竟来自用户，还是来自摘要时的语法选择。</p>

<p lang="en">A user says only “I’m exhausted.” If an assistant compresses the conversation into a Spanish note using agotado, it can leave the same note as a message in which the user explicitly identified himself as male. Once the original message leaves the context, the next assistant can no longer tell whether the gender information came from the user or from a grammatical choice made during summarization.</p>

<p lang="zh-CN">Ian Miao、Fangrui Zhu 和 Bowen Jiang 于 2026 年 11 月 23 日提交的预印本报告，在五个 Qwen3.5 和 Gemma-4 系列模型的问答测试中，移除原文后，用户明确给出的属性召回率从 90% 降到 34%。作者在摘要中用 agotado/a 这样的双形式标记未明示的属性，并在移除原文前核验，把缺乏依据的单一形式改回双形式。五个模型的 F1 均有提升，问答提高 9 到 53 分，智能体交接提高 12 到 40 分。</p>

<p lang="en">In a preprint submitted on November 23, 2026, Ian Miao, Fangrui Zhu, and Bowen Jiang report that recall of explicitly stated attributes in question answering fell from 90% to 34% after the original messages were removed, across five models from the Qwen3.5 and Gemma-4 families. Their method marks unstated attributes with paired forms such as agotado/a and checks the notes before eviction, replacing unsupported single forms with paired ones. F1 improved on all five models, by 9 to 53 points in question answering and 12 to 40 points in agent handovers.</p>

<p lang="zh-CN">对跨语言客服或交接流程，可以准备两条只在某项属性是否明说上有差别的消息，分别生成摘要。如果两条摘要留下同一个有性别标记的词，就要趁原文还在时标明哪条消息没有确认该属性。</p>

<p lang="en">For a multilingual support or handover workflow, try two messages that differ only in whether an attribute is stated explicitly. If both summaries leave the same gender-marked word, flag which message leaves the attribute unknown while the original is still available.</p>
