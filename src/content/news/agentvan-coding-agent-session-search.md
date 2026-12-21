---
category: "open-source"
summaryEn: "AgentVan brings transcript search and worktree organization into one local panel, with a caveat for sessions started elsewhere."
summaryZh: "AgentVan 把会话记录搜索和 worktree 管理放进本地面板；已有会话要显示实时状态，还需在面板内恢复。"
tags: ["coding-agents", "git-worktree", "session-management"]
titleEn: "AgentVan searches coding-agent sessions from a local panel"
titleZh: "AgentVan 用本地面板找回编码代理会话"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-21T18:00:38+08:00"
sources: [{"title": "barantutal/AgentVan", "url": "https://github.com/barantutal/AgentVan"}]
---
<p lang="zh-CN">多个编码代理的会话散落在终端里时，<a href="https://github.com/barantutal/AgentVan">AgentVan</a> 提供一个本地面板来搜索旧记录、查看提示，并通过 Git worktree 为任务安排独立工作目录。项目 README 将它描述为支持 Claude Code、Codex、Gemini CLI 和 Antigravity CLI 的控制面板；持久终端由 tmux 支撑。</p>

<p lang="en">When coding-agent sessions are scattered across terminals, <a href="https://github.com/barantutal/AgentVan">AgentVan</a> offers a local panel for searching transcripts, seeing alerts, and organizing separate task directories with Git worktrees. Its README describes support for Claude Code, Codex, Gemini CLI, and Antigravity CLI, with persistent terminals backed by tmux.</p>

<p lang="zh-CN">有个迁移时值得注意的限制：面板外启动的会话可以从记录中建立索引并搜索，但要显示实时状态，必须在面板内启动或恢复该会话。项目采用 MIT 许可证；以上能力来自项目文档，尚未经本站运行验证。</p>

<p lang="en">There is a useful distinction when bringing existing sessions over: sessions started outside the panel can be indexed from transcripts and searched, but live status requires starting or resuming them inside AgentVan. The project is MIT-licensed. These capabilities are described in its documentation; we have not run it.</p>
