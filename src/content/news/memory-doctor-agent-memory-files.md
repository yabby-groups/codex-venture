---
category: "open-source"
summaryEn: "The offline Python CLI checks file-based agent memory against a byte budget, keeps the original text of moved entries, and supports recovery from backups."
summaryZh: "这个离线 Python 工具按字节检查 Agent 的记忆文件，把选定条目的原文移到详情文件，并支持从备份恢复。"
tags: ["memory-doctor", "agent-memory", "python"]
titleEn: "memory-doctor trims agent memory files while keeping old entries retrievable"
titleZh: "Agent 的记忆文件超了预算，memory-doctor 移走旧条目还能查原文"
type: "open-source"
version: "1.2.0"
verified: "2026-12-13"
status: "current"
tested: false
project: "ca565b4f50a401f5c0f112a6573f433084a0995830eb965dbe2dd35c914a966e"
editorial: {"score": 66, "tier": "standard", "audience": "core"}
published: "2026-12-13T02:00:32+08:00"
sources: [{"title": "yonetomo113/memory-doctor", "url": "https://github.com/yonetomo113/memory-doctor"}]
---
<p lang="zh-CN">Agent 的项目记忆文件超过字节预算时，memory-doctor 可以把选定条目的原文移到可核查的详情文件里。项目 README 还列出两项能力：标记可能过时的内容，以及从备份恢复。旧约定暂时用不到时，移出主文件仍能留一份原文供日后查找。</p>

<p lang="en">When an agent’s project memory file exceeds its byte budget, memory-doctor can move selected entries into detail files where the original text can be checked. The project README also describes flagging potentially stale content and restoring from backups. Moving an old project convention out of the main file leaves a copy you can look up later.</p>

<p lang="zh-CN">整理时可以先用自定的字节上限找出超额文件，再人工判断哪些条目还要留在主文件里。移动后核对详情文件中的原文，并确认备份可用于恢复。README 标注的版本为 1.2.0，适用于文件式记忆，仅用 Python 3 标准库，可离线运行。本文依据项目文档撰写，未实测恢复流程。<a href="https://github.com/yonetomo113/memory-doctor">memory-doctor 项目文档</a></p>

<p lang="en">Start with a byte limit you choose, then review which entries still belong in the main file. After moving an entry, check its original text in the detail file and confirm you have a backup to restore from. The README lists version 1.2.0 for file-based memory. It uses only the Python 3 standard library and can run offline. This account is based on the documentation, with no independent restore test. <a href="https://github.com/yonetomo113/memory-doctor">memory-doctor documentation</a></p>
