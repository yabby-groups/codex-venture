---
category: "open-source"
summaryEn: "Covey keeps requests, human decisions, and results in a Feishu topic while the coding agent runs on your development machine. A sample-data demo shows the workflow."
summaryZh: "Covey 把需求、人工决定和产物放在同一个飞书话题里，实际执行留在开发机上。仓库提供用示例数据走通的演示。"
tags: ["feishu", "coding-agents", "self-hosting"]
titleEn: "Covey gives each coding-agent session its own Feishu topic"
titleZh: "Covey 给每个编程 Agent 会话一个飞书话题"
type: "open-source"
version: "Linux and macOS self-hosting documentation, 2026-11-30"
verified: "2026-11-30"
status: "current"
tested: false
project: "8913e137f22e3111adbaffa91e971bebce9f889303d585547e95c7d9cc31470d"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-11-30T13:05:29+08:00"
sources: [{"title": "ericxk/covey", "url": "https://github.com/ericxk/covey"}]
---
<p lang="zh-CN">Covey 把一个飞书话题对应到一个编程 Agent 会话。按项目文档描述，你发出的需求、Agent 等你拍板的问题和做完后的产物可以留在同一个话题里。Claude Code、Codex 或 Antigravity 在自己的开发机上执行任务。手头有几项工作同时推进时，可以回原话题接着讨论。</p>

<p lang="en">Covey maps a Feishu topic to a coding-agent session. The project documentation describes a workflow where the request, questions that need your decision, and the finished work can all stay in the same topic. Claude Code, Codex, or Antigravity runs on your own development machine. If you have several tasks in progress, you can return to the original topic to pick up the discussion.</p>

<p lang="zh-CN">仓库的三步演示可以先走一遍派发、回答问题和查看产物，看看这种安排是否适合你的团队。演示卡片用的是示例数据。项目采用 MIT 许可证，快速开始列出的自托管前提包括 Linux 或 macOS、Python 3.10+、Node.js 和 npm。本文依据仓库文档，未运行验证，也未核实主机重启后能恢复到哪一步。<a href="https://github.com/ericxk/covey">Covey 项目仓库与演示入口</a></p>

<p lang="en">The repository’s three-step demo walks through assigning work, answering a question, and viewing the result. The demo cards use sample data. Covey is MIT-licensed, and its self-hosting quickstart lists Linux or macOS, Python 3.10+, Node.js, and npm. This account draws on the repository documentation without hands-on testing. How much state survives a host restart remains unverified. <a href="https://github.com/ericxk/covey">Covey repository and demo</a></p>
