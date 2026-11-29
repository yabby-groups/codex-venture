---
category: "agents"
summaryEn: "MemForest batches shared summary updates in a tree. Its authors report faster memory construction than EverMemOS on two benchmarks."
summaryZh: "MemForest 用树管理摘要更新，把同批写入的重复刷新合并。作者报告，它在两项基准上的记忆构建速度高于 EverMemOS。"
tags: ["agent-memory", "memforest", "latency"]
titleEn: "MemForest shortens the chain of calls that update agent memory"
titleZh: "MemForest 缩短了 Agent 写记忆时的模型调用链"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-11-29T15:45:31+08:00"
sources: [{"title": "MemForest: Write-Efficient Agent Memory with Decoupled Extraction and Hierarchical View Maintenance", "url": "https://arxiv.org/abs/2605.23986"}]
---
<p lang="zh-CN">给长期运行的 Agent 写入一段对话，可能要等好几次模型调用依次完成。MemForest 论文作者报告，在所评估的现有记忆系统中，写入一次对话耗时 15 至 53 分钟，大部分时间花在有依赖关系的调用链上。增加并发容量能缩短的时间有限，因为后面的调用要等前面的结果。<a href="https://arxiv.org/abs/2605.23986">论文摘要</a></p>

<p lang="en">Writing one conversation to a long-running agent’s memory can mean waiting for several model calls in sequence. The MemForest authors report that the existing memory systems they evaluated took 15 to 53 minutes to ingest a conversation, with most of that time spent on chains of dependent calls. Extra capacity can only shorten those chains so much because later calls need earlier results. <a href="https://arxiv.org/abs/2605.23986">Paper abstract</a></p>

<p lang="zh-CN">MemForest 独立抽取事实，再按时间顺序组织成树。每个派生视图只根据直接子节点刷新，同一批写入涉及的共同祖先只更新一次，互不依赖的视图可以并行刷新。作者报告，相比 EverMemOS，它在 LongMemEval-S 和 LoCoMo 上的记忆构建速度分别为 4.7 倍和 8.8 倍。排查自己的写入延迟时，可以先标出每次模型调用依赖哪个中间结果，看看最慢的一串调用能否缩短。</p>

<p lang="en">MemForest extracts facts independently and organizes them into a time-ordered tree. Each derived view refreshes from its immediate children. A shared ancestor updates once per batch, and independent views can refresh in parallel. The authors report memory construction at 4.7 times EverMemOS’s speed on LongMemEval-S and 8.8 times on LoCoMo. To diagnose your own write latency, map which intermediate result each model call needs and look for ways to shorten the slowest chain.</p>
