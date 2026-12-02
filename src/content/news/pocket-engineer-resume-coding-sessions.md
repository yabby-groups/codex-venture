---
category: "coding"
summaryEn: "Pocket Engineer documents phone access to server-hosted Claude Code, Codex, and OpenCode sessions. You supply the host and credentials for your chosen agent."
summaryZh: "Pocket Engineer 的文档支持从手机续接服务器上的 Claude Code、Codex 和 OpenCode 会话。使用前要准备主机和所选 Agent 的访问凭据。"
tags: ["pocket-engineer", "coding-agents", "self-hosting"]
titleEn: "Pocket Engineer lets you reopen a coding session from your phone"
titleZh: "合上笔记本，Pocket Engineer 把编码会话留给手机续接"
type: "insights"
version: "Repository README, 2026-12-02"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-03T00:02:26+08:00"
sources: [{"title": "Show HN: Run any coding agent in our own cloud from your phone (OSS)", "url": "https://github.com/plexe-ai/pocketeng"}]
---
<p lang="zh-CN">合上笔记本后，Pocket Engineer 把编码会话留在服务器上，手机可以接着打开同一个会话。项目 README 把断线续接列为主要用途，支持 Claude Code、Codex 和 OpenCode。命令行客户端用 <code>PE_HOST</code> 指定服务器的 IP 或主机名。</p>

<p lang="en">Close your laptop and Pocket Engineer keeps the coding session on your server, where you can reopen it from your phone. The project README lists reconnecting after a disconnect as a main use case and names Claude Code, Codex, and OpenCode as supported agents. The CLI uses <code>PE_HOST</code> to identify the server by IP address or hostname.</p>

<p lang="zh-CN">手头已有常驻开发机，可以先评估自己离开电脑后有多常需要查看同一个会话。要专门开一台云服务器，就把主机费用和所选 Agent 的模型访问开销都算进去。README 列出的前提是 macOS 或 Linux 终端、现有服务器或 AWS 账户，以及所选 Agent 的 API 密钥。仓库采用 Apache-2.0 许可。本文依据项目文档，未运行手机续接。<a href="https://github.com/plexe-ai/pocketeng">Pocket Engineer 仓库</a></p>

<p lang="en">If you already have an always-on development machine, consider how often you need to check the same session away from your desk. If you would spin up a server for it, budget for both hosting and model access. The README requires a macOS or Linux terminal, an existing server or an AWS account, and an API key for the agent you choose. The repository uses Apache 2.0. This account is based on the project documentation. We did not test reconnecting from a phone. <a href="https://github.com/plexe-ai/pocketeng">Pocket Engineer repository</a></p>
