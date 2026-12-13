---
category: "coding"
summaryEn: "Use three short files to keep track of progress, verified details, and rejected approaches. When you resume after compaction, the file index tells the agent where to look before it repeats an old attempt."
summaryZh: "用三份短文件留下进度、已查事实和弃用理由。上下文压缩后，把文件索引贴回提示，让 Agent 在重试之前先找到上次的结果。"
tags: ["coding-agents", "context-compaction", "task-notes"]
titleEn: "Give your coding agent a record of what it already ruled out"
titleZh: "给编程 Agent 留一份弃用笔记，压缩上下文后少走回头路"
blocks: [{"kind": "notice", "text": {"en": "Create a separate file for each section. Replace the bracketed fields as the task progresses.", "zh": "把下面三段分别存成三个文件，随任务推进替换方括号里的内容。"}, "title": {"en": "Set up the notes", "zh": "建立三份笔记"}}, {"code": "# progress.md · 进度 / Progress\n已完成 / Done — [已完成的工作 / completed work]\n下一步 / Next — [下一个具体动作 / next concrete action]\n卡点 / Blocked — [待解决的问题，或填“无” / unresolved blocker or “none”]\n\n# facts.md · 已查事实 / Verified facts\n[查证对象 / item checked] — [确切路径、可用命令或接口字段 / exact path, working command, or API field]\n\n# rejected.md · 弃用方案 / Rejected options\n[尝试了什么 / what was tried] → [观察到什么 / what happened] → [为什么放弃 / why it was dropped]", "file": "", "kind": "code", "language": "text", "title": {"en": "Three short notes to copy", "zh": "可复制的三份短笔记"}}]
type: "tutorials"
version: "Manual workflow based on HRO’s December 13, 2026 write-up"
verified: "2026-12-13"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-13T16:04:16+08:00"
sources: [{"title": "The notes your agent writes itself are the only context that survives a long session", "url": "https://dev.to/horizon-root-odyssey/the-notes-your-agent-writes-itself-are-the-only-context-that-survives-a-long-session-5cdc"}]
---
<p lang="zh-CN">编程 Agent 压缩上下文后，可能记得某个方案被放弃，却想不起当时跑了什么、看到了什么。下次要决定是否重试，就把这两个细节和放弃原因写在同一行，存进独立的弃用笔记。这样，当条件改变时，你也能判断当初的理由是否还成立。</p>

<p lang="en">After a coding agent condenses earlier messages into a summary, it may remember dropping an approach but forget what it ran or what happened. Put the attempt, the observed result, and the reason for dropping it on one line in a separate file. If conditions change later, you can check whether the original reason still holds.</p>

<p lang="zh-CN">Horizon Root Odyssey 的 HRO 在 12 月 13 日分享了自己的三文件做法。开跑前，用下方模板在仓库里建三份短笔记，在任务提示中为每份文件写一行索引，标明路径和用途。到阶段性节点，更新进度，补上刚查实、后面还会用到的信息，再记下已放弃的方案。给每份文件设个行数上限，写满就重写，优先保留会影响下一步判断的条目。<a href="https://dev.to/horizon-root-odyssey/the-notes-your-agent-writes-itself-are-the-only-context-that-survives-a-long-session-5cdc">HRO 的原文</a></p>

<p lang="en">HRO, writing for Horizon Root Odyssey on December 13, described keeping three files. Before starting, use the template below to create them in your repository. Put a one-line entry for each file in the task prompt, with its path and purpose. At each checkpoint, update progress, capture facts you’ve verified and expect to reuse, and record any approaches you’ve ruled out. Set a line limit for each file and rewrite it when it fills up, keeping the entries that could change the next decision. <a href="https://dev.to/horizon-root-odyssey/the-notes-your-agent-writes-itself-are-the-only-context-that-survives-a-long-session-5cdc">HRO’s original post</a></p>

<p lang="zh-CN">压缩后准备续跑时，把索引贴回提示，让 Agent 先读进度，再按眼下的决定查对应文件。比如，它正准备重跑一条命令，就先翻弃用笔记，看看上次的结果和放弃理由是否仍适用。这里的手动流程改编自作者的实践，编辑部未运行验证。</p>

<p lang="en">When you resume after compaction, paste the index back into the prompt. Ask the agent to read the progress file first, then open whichever note bears on the decision at hand. If it’s about to rerun a command, for example, check the rejected-options file to see what happened last time and whether the reason for dropping it still applies. This manual workflow is adapted from HRO’s account and has not been tested by the editors.</p>
