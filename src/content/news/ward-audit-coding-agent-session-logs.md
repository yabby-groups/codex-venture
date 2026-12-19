---
category: "coding"
summaryEn: "Ward’s documentation describes an audit of local Claude Code and Codex session logs for sensitive paths, apparent secrets, destructive commands and network activity."
summaryZh: "Ward 从本地 Claude Code 和 Codex 会话日志中盘点敏感路径、疑似密钥、破坏性命令和网络操作，为后续检查提供线索。"
tags: ["claude-code", "codex", "coding-agents", "audit"]
titleEn: "Ward scans local coding-agent logs for actions worth a closer look"
titleZh: "Ward 扫描本地编码助手日志，找出值得回看的操作"
type: "insights"
version: "README reviewed 2026-12-19"
verified: "2026-12-19"
status: "current"
tested: false
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-19T20:04:43+08:00"
sources: [{"title": "Show HN: Ward – count what Claude Code and Codex did on your Mac", "url": "https://github.com/whereisdw/ward"}]
---
<p lang="zh-CN">想回看编码助手在 Mac 上做过什么，Ward 提供了一个从本地会话日志开始的盘点入口。项目 README 称，<code>ward audit</code> 读取 Claude Code 和 Codex 的日志，统计涉及敏感文件路径的操作、工具输入输出中疑似密钥、破坏性命令以及访问网络的操作。</p>

<p lang="en">Ward offers a starting point for reviewing what coding agents did on a Mac: their local session logs. Its README says <code>ward audit</code> reads Claude Code and Codex logs and counts actions naming sensitive file paths, apparent secrets in tool inputs or outputs, destructive commands, and actions that reached the network.</p>

<p lang="zh-CN"><a href="https://github.com/whereisdw/ward">项目文档</a>中的安装说明面向 Apple Silicon Mac，项目采用 MIT 许可。统计结果适合用来寻找需要进一步检查的记录：命中本身不能证明发生了泄露，未命中也不能证明没有风险。以上是对文档的阅读，本站尚未运行验证。</p>

<p lang="en">The <a href="https://github.com/whereisdw/ward">project documentation</a> provides installation instructions for Apple Silicon Macs; the project is MIT licensed. The counts can help identify records for closer inspection: a match does not by itself prove a leak, and the absence of a match does not prove there was no risk. This is a reading of the documentation; we have not run the tool.</p>
