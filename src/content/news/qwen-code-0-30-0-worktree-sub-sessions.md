---
category: "coding"
summaryEn: "Qwen Code v0.30.0 gives local sub-sessions separate Git checkouts. If both attempts depend on an edit you just made, commit it before launching them."
summaryZh: "Qwen Code v0.30.0 让本地子会话各自在独立的 Git 检出目录里工作。如果两个方案都依赖你刚改的代码，先提交再分派。"
tags: ["qwen-code", "git", "worktree"]
titleEn: "Qwen Code’s isolated sub-sessions start from your last commit"
titleZh: "Qwen Code 隔离子会话从父会话的最新提交起步"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-14T10:00:27+08:00"
sources: [{"title": "Release v0.30.0", "url": "https://github.com/QwenLM/qwen-code/releases/tag/v0.30.0"}]
---
<p lang="zh-CN">把同一个改动分给两个 Qwen Code 本地子会话之前，先跑一次 <code>git status</code>。Qwen Code 于 2026 年 12 月 13 日发布的 v0.30.0 支持为本地子会话设置 <code>isolation: "worktree"</code>，让两个子会话各自在独立的 Git 检出目录里改代码。它们都从父会话的 <code>HEAD</code> 提交起步，父会话中已暂存但未提交的改动、未暂存的修改和未跟踪的文件都不会随之带过去。<a href="https://github.com/QwenLM/qwen-code/releases/tag/v0.30.0">发布说明</a></p>

<p lang="en">Run <code>git status</code> before sending two Qwen Code sub-sessions off to try different fixes. Released on December 13, 2026, Qwen Code v0.30.0 lets local sub-sessions use <code>isolation: "worktree"</code> so each can edit a separate Git checkout. Both start from the parent session’s <code>HEAD</code> commit, leaving behind staged but uncommitted changes, unstaged edits, and untracked files. <a href="https://github.com/QwenLM/qwen-code/releases/tag/v0.30.0">Release notes</a></p>

<p lang="zh-CN">比如父会话刚改了一个函数签名，接下来要让两个子会话分别尝试更新调用方。若签名还没提交，两边看到的都是旧版。先把两个方案都依赖的改动提交到父会话的 <code>HEAD</code>，再启动子会话，两边就能从同一份新版代码起步。</p>

<p lang="en">Say you’ve just changed a function signature and want two sub-sessions to try different ways of updating its callers. If the signature change is still uncommitted, both will see the old one. Commit the change both attempts depend on before launching the sub-sessions, and they’ll start from the same updated code.</p>
