---
category: "coding"
summaryEn: "Qwen Code v0.29.1 adds a shared setting for where the CLI and Web Shell create, restore, and clean up session worktrees."
summaryZh: "Qwen Code v0.29.1 新增配置项，CLI 和 Web Shell 创建、恢复和清理会话工作树时都使用该路径。"
tags: ["qwen-code", "git", "worktrees"]
titleEn: "Qwen Code lets you choose where session worktrees live"
titleZh: "Qwen Code 的会话工作树可以自定义存放目录"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-11-30T08:06:13+08:00"
sources: [{"title": "Release v0.29.1", "url": "https://github.com/QwenLM/qwen-code/releases/tag/v0.29.1"}]
---
<p lang="zh-CN">在同一个仓库里并行跑多个 Qwen Code 会话时，现在可以用 <code>worktree.root</code> 指定会话工作树的存放位置。v0.29.1 加入了这个配置项，默认目录是 <code>.qwen/worktrees</code>。</p>

<p lang="en">If you run multiple Qwen Code sessions in the same repository, you can now use <code>worktree.root</code> to choose where their worktrees are stored. The setting is new in v0.29.1 and defaults to <code>.qwen/worktrees</code>.</p>

<p lang="zh-CN">CLI 和 Web Shell 在创建、恢复和清理会话工作树时都会使用这项配置。如果在默认目录里找不到会话工作树，可以先检查是否设置了自定义路径。<a href="https://github.com/QwenLM/qwen-code/releases/tag/v0.29.1">v0.29.1 发布说明</a></p>

<p lang="en">Both the CLI and Web Shell use the setting when creating, restoring, and cleaning up session worktrees. If a worktree is missing from the default directory, check whether a custom path is configured. <a href="https://github.com/QwenLM/qwen-code/releases/tag/v0.29.1">v0.29.1 release notes</a></p>
