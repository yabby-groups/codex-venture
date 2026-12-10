---
category: "agents"
summaryEn: "memxray flags stale, duplicate, and non-expiring records in Redis and Postgres. Redis access times and partial Postgres scans affect how you run it and read the results."
summaryZh: "memxray 能标出 Redis 和 Postgres 中陈旧、重复或没有过期时间的记忆。Redis 读取可能影响淘汰策略，Postgres 大表则可能只扫到部分行。"
tags: ["agent-memory", "redis", "postgres"]
titleEn: "memxray flags agent memories that never expire"
titleZh: "Agent 的记忆库越存越大，memxray 能找出哪些记录没有过期时间"
type: "open-source"
version: "Early project, Python 3.10+"
verified: "2026-12-10"
status: "current"
tested: false
project: "b263f655cd971e7666aab26fd038c52fb5bb246c700d2b8c469e666ade220402"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-10T20:00:37+08:00"
sources: [{"title": "mac146/memxray", "url": "https://github.com/mac146/memxray"}]
---
<p lang="zh-CN">如果 Agent 的长期记忆越存越多，memxray 可以扫描 Redis 或 Postgres，标出没有过期时间、已经陈旧或重复存储的记录。项目目前处于早期阶段，报告中的标记适合逐条复核。</p>

<p lang="en">If an agent’s long-term memory keeps growing, memxray can scan Redis or Postgres for entries with no expiry, stale entries, and duplicates. The project is at an early stage, and the report’s flags are leads to review individually.</p>

<p lang="zh-CN">扫描 Redis 前要看版本和权限。按 README 的说明，Redis 低于 7.2，或访问账号缺少 <code>+client|no-touch</code> 权限时，读取值会更新键的最近访问时间，可能影响依赖访问记录的淘汰策略。此时可以用 <code>--no-content</code> 跳过值读取。对于 Postgres，大表可能只读到行数预算内的一部分，报告会标明哪些表只扫了部分。</p>

<p lang="en">Check the Redis version and permissions before scanning. According to the README, reading values updates a key’s last-access time on Redis versions before 7.2 or when the account lacks <code>+client|no-touch</code>. That can affect eviction policies that depend on access history. Use <code>--no-content</code> to skip reading values in those cases. For Postgres, the row budget can leave large tables partially scanned, and the report marks those tables.</p>

<p lang="zh-CN">内容检查也有边界。维护者报告，模式规则在自有测试集中漏掉了全部 25 条伪装内容或虚假事实记忆。本文依据项目文档，未运行扫描。<a href="https://github.com/mac146/memxray">memxray 项目仓库</a></p>

<p lang="en">The content checks have limits too. The maintainers report that pattern rules missed all 25 disguised or false-fact memories in their own test set. This write-up is based on the project documentation, and we did not run a scan. <a href="https://github.com/mac146/memxray">memxray repository</a></p>
