---
category: "open-source"
summaryEn: "Bonito Drive documents session-level undo for a self-hosted shared folder, with a distinction between MCP tokens and access through a mounted folder."
summaryZh: "Bonito Drive 的文档介绍了自托管共享文件夹的会话级撤销，也说明了 MCP 令牌与挂载目录权限的区别。"
tags: ["agents", "file-management", "self-hosted"]
titleEn: "Bonito Drive aims to undo a whole agent session"
titleZh: "Bonito Drive 想让你一次撤销整个 agent 会话"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-31T18:00:25+08:00"
sources: [{"title": "bonito-labs/drive", "url": "https://github.com/bonito-labs/drive"}]
---
<p lang="zh-CN">如果一个 agent 会话改坏了多个文件，<a href="https://github.com/bonito-labs/drive">Bonito Drive</a> 的项目文档称，可以一次撤销该会话的全部改动，同时保留其他会话后来保存的编辑。它把共享文件夹放在自己的电脑或服务器上，并保存文件的早期版本。</p>

<p lang="en">If an agent session changes several files, <a href="https://github.com/bonito-labs/drive">Bonito Drive</a> says its shared folder can undo all changes from that session while preserving later edits saved under other sessions. The project runs on your own computer or server and keeps earlier file versions.</p>

<p lang="zh-CN">README 称，Claude Code 和 Codex 等 agent 可通过 MCP 连接，每个 agent 使用独立令牌，令牌可限制在一个文件夹内；通过挂载文件夹工作的 agent 则使用用户的访问权限。回滚也有边界：共用文件夹或登录身份的写入者不能分别撤销。这些能力来自项目文档，尚无本批次的运行测试；项目采用 Apache-2.0 许可证。</p>

<p lang="en">According to the README, agents such as Claude Code and Codex can connect through MCP using separate tokens, each of which can be restricted to one folder. An agent working through a mounted folder uses the user's access. There is also an undo boundary: writers sharing a folder or sign-in cannot be undone separately. These capabilities are described in the project documentation and have not been tested for this batch; the project is licensed under Apache-2.0.</p>
