---
category: "coding"
summaryEn: "Howdunnit’s Windows meeting helper draws on three project records so you can check where an implementation lives, when it changed, and why."
summaryZh: "Howdunnit 面向 Windows，把当前代码、Git 提交和 Claude Code 旧对话放在一起，方便交接时核对改了什么、当时为什么改。"
tags: ["claude-code", "git", "windows"]
titleEn: "Howdunnit looks to Git and old Claude Code chats for the reason behind a change"
titleZh: "交接时被问为什么这么改，Howdunnit 去 Git 和旧会话里找出处"
type: "insights"
version: "Windows 10 and 11, website reviewed December 2, 2026"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-03T04:01:36+08:00"
sources: [{"title": "Show HN: Howdunnit – Live meeting answers from code, Git and Claude Code history", "url": "https://howdunnit.com/"}]
---
<p lang="zh-CN">交接时被问到「当初为什么这么改」，Howdunnit 的官网示例把答案拆到三份材料里。以一次会话刷新逻辑的迁移为例，当前代码给出实现位置，Git 提交记录了迁移，旧 Claude Code 对话则留下了当时排查到的问题。官网用这个例子展示会议中的回答如何附上出处。<a href="https://howdunnit.com/">Howdunnit 官网</a></p>

<p lang="en">When someone asks why a change was made, Howdunnit’s website shows how three records can answer different parts of the question. In its example of a change to session refresh logic, the code shows where it lives, a Git commit records the move, and an old Claude Code conversation captures the problem the team was investigating. The site uses the example to illustrate how an answer can carry its sources into a meeting. <a href="https://howdunnit.com/">Howdunnit website</a></p>

<p lang="zh-CN">官网列出的平台是 Windows 10 和 11，并称选定项目文件夹后，会在电脑上为代码、Git 历史和相关 Claude Code 对话建立索引。准备交接时，可以先挑一个自己记得的决策，用代码核对现状，用提交核对改动，再回到对话确认当时记录的原因。本文依据官网示例，未运行软件或验证回答准确性。</p>

<p lang="en">The site lists Windows 10 and 11 and says that selecting a project folder indexes its code, Git history, and related Claude Code conversations on the PC. Before a handover, pick a decision you remember. Check the current behavior against the code, the change against the commit, and the recorded rationale against the conversation. This write-up draws on the website example, without running the app or checking answer accuracy.</p>
