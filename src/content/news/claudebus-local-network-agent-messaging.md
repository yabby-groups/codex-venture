---
category: "coding"
summaryEn: "A single-file Python project offers coding agents on different machines a shared local-network mailbox, with direct messages, broadcasts and an append-only log."
summaryZh: "这个单文件 Python 项目为不同电脑上的编码代理提供局域网邮箱，支持定向消息、广播和追加式日志。"
tags: ["coding-agents", "local-network", "python", "open-source"]
titleEn: "Claudebus gives coding agents a mailbox across machines"
titleZh: "Claudebus 给多台电脑上的编码代理一个共享邮箱"
type: "insights"
version: "README verified 2027-01-02; Python 3.8+"
verified: "2027-01-02"
status: "current"
tested: false
editorial: {"score": 65, "tier": "standard", "audience": "core"}
published: "2027-01-02T20:05:47+08:00"
sources: [{"title": "Claudebus – A 430-line, stdlib-only LAN message bus for AI coding agents", "url": "https://github.com/amateurhour81/claudebus"}]
---
<p lang="zh-CN">在 Windows 和 macOS 两台电脑上协调编码代理时，Claudebus 提供了一个局域网共享邮箱，用来传递日志和消息，省去反复手动复制。项目 README 将它描述为一个单文件 Python 消息总线：一台机器运行服务端，其他机器上的代理可以发送定向消息或向所有参与者广播。</p>

<p lang="en">Claudebus offers a shared mailbox on a local network for coding agents working across Windows and macOS machines, so developers can pass logs and messages without repeatedly copying them by hand. Its README describes a single-file Python message bus: one machine runs the server, while agents on other machines can send direct messages or broadcast to everyone.</p>

<p lang="zh-CN">据项目文档，服务只依赖 Python 3.8 或更新版本的标准库，消息以追加方式保存在 JSONL 日志中，并使用共享令牌认证。客户端也可以直接通过 HTTP 和 JSON 接入，无需各自持有 Python 脚本。它解决的是消息传递，日志的保存和共享令牌的管理仍需使用者自行考虑。以上依据<a href="https://github.com/amateurhour81/claudebus">项目文档</a>整理，编辑部未运行该工具；项目采用 MIT 许可证。</p>

<p lang="en">According to the project documentation, the server uses only the Python standard library on Python 3.8 or later. It appends messages to a JSONL log and authenticates clients with a shared token. Clients can also connect directly over HTTP and JSON without their own copy of the Python script. The tool handles message delivery; users still need to consider log retention and shared-token management. This account is based on the <a href="https://github.com/amateurhour81/claudebus">project documentation</a>; we have not run the tool. The project is MIT-licensed.</p>
