---
category: "coding"
summaryEn: "Agent-librarian’s design offers a way to check an old project note against newer evidence before deciding whether to keep it."
summaryZh: "agent-librarian 的设计给出一种清理顺序。先找回旧笔记的出处，再用新记录判断它还适不适用。"
tags: ["agent-librarian", "claude-code", "agent-memory", "bun"]
titleEn: "Trace a stale Claude Code memory back to its source"
titleZh: "Claude Code 总按旧约定办事？先追查那条项目记忆的出处"
type: "insights"
version: "Claude Code file layout and Bun scope in project README"
verified: "2026-12-08"
status: "current"
tested: false
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-08T16:04:18+08:00"
sources: [{"title": "Show HN: Agent-librarian – find the stale notes in Claude Code's memory", "url": "https://github.com/gesposito/agent-librarian"}]
---
<p lang="zh-CN">如果 Claude Code 又按旧的接口约定办事，可以先从它反复引用的那条记忆查起。agent-librarian 的作者把这类清理分成两件事。程序整理记录和出处，读者根据证据作判断。README 列出的资料包括 Claude Code 的项目记忆、会话转录、提示历史、技能和 MCP 配置。MCP 配置记录了代理可接入的工具服务。</p>

<p lang="en">When Claude Code keeps following an outdated interface convention, start with the memory note it keeps citing. The authors of agent-librarian divide the cleanup between code that organizes the records and their sources and a reader who weighs the evidence. The README lists Claude Code project memory, transcripts, prompt history, skills, and MCP configuration, which identifies tool services the agent can connect to.</p>

<p lang="zh-CN">可以把这个思路用在单条笔记上。先找到它依据的原始记录，再查有没有更新的迁移决定或会话记录能推翻它，最后决定保留、改写还是删除。按项目文档，工具目前面向 Claude Code 的文件布局，使用 Bun 运行 TypeScript。本文依据 README，未运行验证。<a href="https://github.com/gesposito/agent-librarian">项目仓库</a></p>

<p lang="en">Try the same approach on one note. Find the record it came from, look for a newer migration decision or transcript that supersedes it, then decide whether to keep, revise, or delete the note. The project documents support for Claude Code’s current file layout and uses Bun to run TypeScript. This write-up is based on the README, without a runtime test. <a href="https://github.com/gesposito/agent-librarian">Project repository</a></p>
