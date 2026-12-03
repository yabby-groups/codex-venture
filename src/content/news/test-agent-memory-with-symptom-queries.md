---
category: "agents"
summaryEn: "Ask about each stored fact twice, once with its technical terms and once in the language of a developer seeing the symptom. Compare first-place and top-K hits to see whether retrieval or ranking needs work."
summaryZh: "对同一条项目记忆问两遍，一遍用原术语，一遍只描述症状。分别看目标条目能否进前 K 位、能否排在第一，再决定先改检索还是试重排。"
tags: ["agent-memory", "retrieval", "reranking", "amem"]
titleEn: "Can your coding agent find a memory when you describe only the symptom?"
titleZh: "只描述症状，编码 Agent 还能找回那条项目记忆吗？"
type: "workflows"
version: "Method based on Nevals’s November 30, 2026 amem write-up. Applies to retrieval systems that expose ranked candidates."
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-12-03T08:00:35+08:00"
sources: [{"title": "I nearly doubled my coding agent's memory recall with a 22M-parameter reranker (trained for under $5)", "url": "https://dev.to/n3va1s/i-nearly-doubled-my-coding-agents-memory-recall-with-a-22m-parameter-reranker-trained-for-under-2m6h"}]
---
<p lang="zh-CN">开发者问「怎么用多张卡一起训练」，项目记忆里却只写了 <code>trainer=ddp</code>。amem 作者 Nevals 用这个例子指出自家手写评测的一个盲点。作者报告，本地检索在手写题上有 88% 的首位命中率，但这些题往往和目标记忆共用词汇。<a href="https://dev.to/n3va1s/i-nearly-doubled-my-coding-agents-memory-recall-with-a-22m-parameter-reranker-trained-for-under-2m6h">Nevals 的原文</a></p>

<p lang="en">A developer asks how to train on multiple GPUs, while the project memory says <code>trainer=ddp</code>. Nevals, the author of amem, uses that example to show a blind spot in the project’s hand-written benchmark. The author reports that local retrieval ranked the right memory first on 88% of those questions, which often shared vocabulary with the target entry. <a href="https://dev.to/n3va1s/i-nearly-doubled-my-coding-agents-memory-recall-with-a-22m-parameter-reranker-trained-for-under-2m6h">Nevals’s write-up</a></p>

<p lang="zh-CN">从自己的记忆库里挑几条确实存在的事实，先记下各自对应的条目。每条写两道指向同一事实的题。第一道沿用记忆里的术语，第二道只写开发者能观察到的症状或想完成的动作，省去配置键、缩写和文件名。固定记忆库和检索设置，把两类题分开计分。每类都记录目标条目排第一的次数，以及它出现在前 K 位的次数，K 取你的检索流程实际会保留或检查的候选数。</p>

<p lang="en">Choose a few facts already in your memory store and record the target entry for each. Write two questions about the same fact. Use the stored terminology in the first. In the second, describe only the symptom a developer can observe or the action they want to take, leaving out config keys, acronyms, and filenames. Keep the store and retrieval settings fixed and score the two sets separately. Count how often the target ranks first and how often it appears in the top K, where K is the number of candidates your pipeline keeps or inspects.</p>

<p lang="zh-CN">如果症状题常能在前 K 位找到目标，却很少排到第一，可以用同一批候选测试重排，也就是让第二个排序步骤重新给已有候选排序。如果目标经常连前 K 位都进不了，先检查候选检索或记忆条目的写法。只接收这 K 条候选的重排器没有机会补回未入选的条目。</p>

<p lang="en">If symptom questions often retrieve the right entry in the top K but rarely rank it first, test a reranker, which reorders the existing candidates, on that same candidate set. If the entry usually falls outside the top K, inspect candidate retrieval or the wording of the stored entries first. A reranker that receives only those K entries has no opportunity to recover an omitted entry.</p>
