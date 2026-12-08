---
category: "coding"
summaryEn: "Redis Audit’s documentation shows how a code review and an approved read-only instance check can help prioritize cache investigation."
summaryZh: "Redis Audit 的文档示例把代码里的过期设置和实例驱逐线索放在一起，帮助判断先排查哪条缓存写入路径。"
tags: ["redis", "valkey", "dragonfly", "caching"]
titleEn: "Which cache write should you inspect when keys are being evicted?"
titleZh: "缓存开始驱逐键，先排查哪条写入路径？"
type: "insights"
version: "Redis, Valkey, and Dragonfly scope in project README"
verified: "2026-12-08"
status: "current"
tested: false
editorial: {"score": 64, "tier": "standard", "audience": "vertical"}
published: "2026-12-08T16:04:18+08:00"
sources: [{"title": "Show HN: A safer way to let agents audit your Redis/Valkey", "url": "https://github.com/dragonflydb/redis-audit-skill"}]
---
<p lang="zh-CN">发现一处缓存写入没设 TTL，也就是没有在这条写入里指定过期时间，可以先记下它对应的写入路径，再看实例是否正在驱逐键。Redis Audit 的 README 用这两条线索演示报告会怎么写。项目文档描述的顺序是先审代码，经用户同意后才只读查看运行中的 Redis、Valkey 或 Dragonfly 实例。</p>

<p lang="en">When you find a cache write with no TTL, meaning the write sets no expiration, note the write path and check whether the instance is evicting keys. The Redis Audit README uses those two clues to illustrate its report. The documented workflow starts with a code review and proceeds to read-only inspection of a running Redis, Valkey, or Dragonfly instance after user approval.</p>

<p lang="zh-CN">需要判断先查哪条写入路径时，可以先在仓库里核实过期时间是否在别处统一设置。如果确实有未设置过期时间的写入，再决定是否授权查看实例驱逐情况。两条线索都出现时，可以优先查这条路径写入的键是否随时间累积。README 的场景是项目方的演示，本文未运行审计。<a href="https://github.com/dragonflydb/redis-audit-skill">Redis Audit 项目仓库</a></p>

<p lang="en">To decide which write path to investigate first, check the repository for a shared expiration setting. If you confirm that some writes have no expiry, decide whether to approve a check of instance evictions. When both clues are present, prioritize checking whether keys written through that path accumulate over time. The scenario comes from the project’s illustrative example and was not tested here. <a href="https://github.com/dragonflydb/redis-audit-skill">Redis Audit repository</a></p>
