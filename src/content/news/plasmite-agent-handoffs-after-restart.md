---
category: "open-source"
summaryEn: "Plasmite keeps a numbered JSON message pool on disk. Local readers can tell where to resume if the pool has already overwritten unread messages."
summaryZh: "Plasmite 把带序号的 JSON 消息留在磁盘上。未读消息被覆盖时，本地读取会报告缺口和可接续的位置。"
tags: ["plasmite", "ipc", "agents"]
titleEn: "How agents can resume reading a Plasmite pool after a restart"
titleZh: "本地 Agent 重启后，怎么接着读 Plasmite 消息池？"
type: "insights"
version: "Repository documentation, 2026-12-10"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-11T12:07:47+08:00"
sources: [{"title": "Show HN: Plasmite 2.0 – Schemaless IPC for agent swarms and small devices", "url": "https://github.com/sandover/plasmite"}]
---
<p lang="zh-CN">如果两个本地 Agent 用 Plasmite 交接任务，可以把最后读到的消息序号另存起来，重启后用它判断该从哪里接着读。项目 README 把消息池描述为磁盘上的定长 JSON 环形缓冲区。多个进程可以同时读写，程序退出后消息池仍在，本地使用无需服务器。</p>

<p lang="en">If two local agents use Plasmite for handoffs, they can save the last sequence number they read and use it to work out where to resume after a restart. The README describes each pool as a fixed-size ring buffer of JSON messages on disk. Multiple processes can read and write concurrently, the pool outlives them, and local use requires no server.</p>

<p lang="zh-CN">写满后，新消息会覆盖最旧的消息。如果读者离开太久，回来时未读消息已被覆盖，本地或 HTTPS 读取会报告首个缺失序号和可接续的位置。UDP 可能静默丢包。需要长期保留的交接决定应另存。本文依据项目文档，未运行重启或高负载测试。<a href="https://github.com/sandover/plasmite">Plasmite 项目</a></p>

<p lang="en">Once the pool fills, new messages overwrite the oldest ones. If a reader returns after unread messages have been overwritten, local and HTTPS reads report the first missing sequence number and where to continue. UDP can lose messages silently. Save handoff decisions elsewhere if they need to outlast the buffer. This overview draws on the project documentation, without running restart or load tests. <a href="https://github.com/sandover/plasmite">Plasmite repository</a></p>
