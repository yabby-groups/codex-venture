---
category: "open-source"
summaryEn: "tupley proposes rolling back a coding agent’s files and conversation together after a tool call, with a clear boundary around external effects."
summaryZh: "tupley 尝试按工具调用同时回退文件和对话，但已推送提交、数据库写入等外部操作不在撤销范围内。"
tags: ["coding-agents", "undo", "open-source"]
titleEn: "tupley gives coding agents an undo boundary for files and conversation"
titleZh: "给编程 Agent 一个撤销键：tupley 同时回退文件和对话"
type: "open-source"
version: "README，2026-12-30 核验"
verified: "2026-12-30"
status: "current"
tested: false
project: "950143f31c71bbca2143b36f97be8bb8db804813d4eef4610449de8041152cb7"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-30T22:00:33+08:00"
sources: [{"title": "tupleyai/tupley-cli", "url": "https://github.com/tupleyai/tupley-cli"}]
---
<p lang="zh-CN">编程 Agent 用 shell 改坏文件后，tupley 的思路是把工作区和对话一起回退：项目 README 称，它会在每次工具调用后保存两者，<code>tupley undo</code> 撤销最后一次调用，<code>tupley rewind &lt;n&gt;</code> 则回到指定步骤。这样，回退的不只是文件，Agent 对那次操作的对话记忆也会随之恢复。</p>

<p lang="en">When a coding agent damages files through the shell, tupley aims to roll back the workspace and conversation together. Its README says it saves both after each tool call: <code>tupley undo</code> reverses the last call, while <code>tupley rewind &lt;n&gt;</code> returns to a selected step. That restores the agent’s conversational memory of the operation alongside the files.</p>

<p lang="zh-CN">这个撤销键只覆盖工作区和对话：已经推送的提交、外部 API 调用、数据库写入、磁盘其他位置的文件以及正在运行的进程都不会被撤销。项目还称，步骤可以在另一台机器上恢复；演示使用的是脚本替代 Agent，并非 Agent 实际运行的记录。以上能力来自<a href="https://github.com/tupleyai/tupley-cli">项目文档</a>，尚未经过本站运行验证。</p>

<p lang="en">The undo boundary is the workspace and conversation. It does not reverse pushed commits, external API calls, database writes, files elsewhere on disk, or running processes. The project also says steps can be restored on another machine. Its demonstration uses a script in place of an agent, rather than an actual agent run. These capabilities come from the <a href="https://github.com/tupleyai/tupley-cli">project documentation</a>; we have not run the tool.</p>
