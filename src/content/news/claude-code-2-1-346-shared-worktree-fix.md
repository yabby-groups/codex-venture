---
category: "coding"
summaryEn: "Deleting a background session could wipe uncommitted work from a directory another session still used. Version 2.1.346 fixes that cleanup bug."
summaryZh: "通过 `claude agents` 删除后台会话时，旧版可能连另一个会话正在使用的目录和其中未提交的改动一起删掉。v2.1.346 修复了这处清理问题。"
tags: ["claude-code", "git", "worktree"]
titleEn: "Claude Code fixes a bug that could delete another session’s worktree"
titleZh: "Claude Code 修复后台会话清理误删共享工作树的问题"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-12T12:01:01+08:00"
sources: [{"title": "v2.1.346", "url": "https://github.com/anthropics/claude-code/releases/tag/v2.1.346"}]
---
<p lang="zh-CN">Anthropic 12 月 11 日发布的 Claude Code v2.1.346 修复了一处会话清理问题。此前，通过 <code>claude agents</code> 删除后台会话时，可能连另一个会话正在使用的 Git 工作树（worktree）也一起删掉，导致其中未提交的改动丢失。两个会话可以共用同一份工作目录，所以删的是旧会话，受影响的却可能是还在进行的任务。<a href="https://github.com/anthropics/claude-code/releases/tag/v2.1.346">发布说明</a></p>

<p lang="en">Anthropic’s December 11 release of Claude Code v2.1.346 fixes a session cleanup bug. Deleting a background session through <code>claude agents</code> could also remove a Git worktree, or working directory, still in use by another session. Any uncommitted changes in that directory could be lost, even if the session you meant to delete was already finished. <a href="https://github.com/anthropics/claude-code/releases/tag/v2.1.346">Release notes</a></p>

<p lang="zh-CN">清理前先核对当前运行的版本是否已包含修复，再确认哪些会话指向同一个目录。在准备清理的工作树里运行 <code>git status</code>，看到还有未提交的改动或未跟踪的文件，就先保存需要保留的内容。</p>

<p lang="en">Before cleaning up, check that the version you’re running includes the fix and identify any sessions that share a working directory. Run <code>git status</code> in the worktree you’re about to clean up. If it shows uncommitted changes or untracked files, save anything you need to keep first.</p>
