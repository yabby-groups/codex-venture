---
category: "coding"
summaryEn: "If you work on fixes and features in separate Git worktrees, the location associated with your session now determines which workspace memory carries over. The release also adds a command for migrating older worktree memory."
summaryZh: "在不同 Git worktree 里并行修复问题和开发功能时，可以通过会话关联的位置判断会沿用哪份工作区记忆。新版也提供了迁移旧 worktree 记忆的命令。"
tags: ["qwen-code", "git-worktree", "workspace-memory"]
titleEn: "Qwen Code v0.29.0 carries workspace memory across task worktrees"
titleZh: "Qwen Code v0.29.0 让工作区记忆跨任务 worktree 保留"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-11-29T09:05:11+08:00"
sources: [{"title": "Release v0.29.0", "url": "https://github.com/QwenLM/qwen-code/releases/tag/v0.29.0"}]
---
<p lang="zh-CN">Qwen Code 于 11 月 28 日发布 v0.29.0。新版让工作区记忆可以跨任务 worktree 保留。按发布说明，记忆归属取决于会话的启动目录或已注册的工作区。用不同 Git worktree 并行开发时，项目约定能否沿用，要看会话关联的是哪个工作区。</p>

<p lang="en">Qwen Code released v0.29.0 on November 28. Workspace memory can now persist across task worktrees. The release notes say it is tied to the directory where the session started or to a registered workspace. If you use separate Git worktrees for parallel tasks, check which workspace the session is associated with to see which project conventions it can carry forward.</p>

<p lang="zh-CN">如果项目约定已经记在旧 worktree 里，可以从新版提供的 <code>/memory migrate-worktree</code> 命令入手。<a href="https://github.com/QwenLM/qwen-code/releases/tag/v0.29.0">v0.29.0 发布说明</a></p>

<p lang="en">If your project conventions are already stored in an older worktree, the new <code>/memory migrate-worktree</code> command is the starting point for moving them over. <a href="https://github.com/QwenLM/qwen-code/releases/tag/v0.29.0">v0.29.0 release notes</a></p>
