---
category: "coding"
summaryEn: "WarmPass describes a short handoff drawn from local session logs. Its five fields also work as a checklist when you switch coding agents and write the handoff yourself."
summaryZh: "WarmPass 的文档介绍了如何用本地会话日志做简短交接。临时更换编码助手时，也可以照它列出的五项手写一份。"
tags: ["warmpass", "coding-agents", "session-handoff"]
titleEn: "Switching coding agents? Pass along the fixes that failed"
titleZh: "换编码助手时，把试过但没用的修法也交接过去"
blocks: [{"kind": "notice", "text": {"en": "The README shows an Antigravity-to-Claude Code handoff. The project also lists Codex, and the Claude Code-to-Codex handoff remains unverified here.", "zh": "README 演示了从 Antigravity 交接到 Claude Code。项目也列出了 Codex，但本文未验证 Claude Code 到 Codex 的交接。"}, "title": {"en": "Which handoff does the README show?", "zh": "README 演示的是哪条交接路线？"}}]
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-12T08:10:39+08:00"
sources: [{"title": "zhiyuanvision-lang/WarmPass", "url": "https://github.com/zhiyuanvision-lang/WarmPass"}]
---
<p lang="zh-CN">修 bug 修到一半碰上限流，交接时值得写下刚试过哪条修复路径，以及为什么放弃。WarmPass 在 2026 年 12 月 11 日收录的项目文档中描述了一种做法：以只读方式读取电脑上的会话日志，为接手的编码助手提供一份本地摘要。项目标称摘要少于 1,500 token。<a href="https://github.com/zhiyuanvision-lang/WarmPass">WarmPass 项目文档</a></p>

<p lang="en">If you hit a rate limit halfway through a bug fix, tell the next coding agent which fix you already tried and why you dropped it. In project documentation recorded on December 11, 2026, WarmPass describes reading the previous agent’s session log on your computer in read-only mode and preparing a local handoff summary. The project says the summary stays under 1,500 tokens. <a href="https://github.com/zhiyuanvision-lang/WarmPass">WarmPass project documentation</a></p>

<h2><span lang="zh-CN">手写交接时可以保留的五项</span><span lang="en">Five things to include in a manual handoff</span></h2>

<ul><li><span lang="zh-CN">当前目标，写清要修哪个问题。</span><span lang="en">The current goal, including the bug to fix.</span></li><li><span lang="zh-CN">已经做出的决定，写清接手时要沿用哪些选择。</span><span lang="en">Decisions already made and which ones to carry forward.</span></li><li><span lang="zh-CN">失败的尝试，写清试了什么、为什么行不通。</span><span lang="en">Failed attempts, including what you tried and why it failed.</span></li><li><span lang="zh-CN">还未提交的文件，列出接手时需要查看的路径。</span><span lang="en">Uncommitted files the next agent should inspect.</span></li><li><span lang="zh-CN">下一步，写一个可以直接开始的动作。</span><span lang="en">The next action the agent can start right away.</span></li></ul>
