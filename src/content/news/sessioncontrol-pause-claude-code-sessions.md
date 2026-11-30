---
category: "coding"
summaryEn: "SessionControl adds a shared set of controls to Claude Code desktop. Use Pause to let each session finish its current step and save a handoff, or Stop to interrupt active sessions and their subagents."
summaryZh: "SessionControl 把多路 Claude Code 桌面会话的控制集中到标题栏。能等当前步骤收尾就用 Pause 留下交接笔记，需要立刻中断会话和子 Agent 就用 Stop。"
tags: ["claude-code", "sessioncontrol", "session-management"]
titleEn: "Pause several Claude Code sessions and pick up from handoff notes"
titleZh: "让多路 Claude Code 会话先收尾，回来按交接笔记续跑"
type: "workflows"
version: "Claude Code desktop, SessionControl as documented on 2026-11-29"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-11-30T14:00:11+08:00"
sources: [{"title": "Life calls? Pause every Claude Code session.", "url": "https://dev.to/gde03/life-calls-pause-every-claude-code-session-phk"}]
---
<p lang="zh-CN">如果临时要离开电脑，但手头几路 Claude Code 都还在跑，可以先装好 SessionControl。按开发者 Giulio D’Erme 的说明，在 Claude Code 的终端会话提示符输入 <code>/plugin install session-control --marketplace GiulioDER/claude-session-control</code>。安装后，桌面应用的标题栏应出现 Pause、Resume 和 Stop 三个按钮。</p>

<p lang="en">If you sometimes need to step away while several Claude Code sessions are still running, you can set up SessionControl ahead of time. Following developer Giulio D’Erme’s instructions, enter <code>/plugin install session-control --marketplace GiulioDER/claude-session-control</code> at the prompt in a Claude Code terminal session. After installation, Pause, Resume, and Stop should appear in the desktop app’s title bar.</p>

<p lang="zh-CN">在标题栏点一次 Pause，每个正在工作的会话会先完成当前步骤，写下交接笔记，然后等待。离开前要给当前步骤留出收尾时间。回来后点 Resume，各路会话会根据各自的交接笔记继续。</p>

<p lang="en">Click Pause once in the title bar. Each active session finishes its current step, writes a handoff note, and then waits. Allow time for those steps to finish before you leave. When you return, click Resume and each session picks up from its own handoff note.</p>

<p lang="zh-CN">如果连当前步骤也得马上停，选 Stop。确认后，它会中断正在工作的会话及其子 Agent。标题栏会分别显示工作中的会话数和子 Agent 数，方便你在确认前看清会影响多少路任务。</p>

<p lang="en">If the current steps need to stop immediately, choose Stop. Once confirmed, it interrupts all active sessions and their subagents. The title bar counts active sessions and subagents separately, so you can see what the stop will affect before confirming.</p>

<p lang="zh-CN">D’Erme 在 2026 年 11 月 29 日的发布帖中表示，他已在 Windows 上测试。macOS 支持仍属实验性，他尚未在 Mac 上测试。本文依据作者说明，本站未运行验证。<a href="https://dev.to/gde03/life-calls-pause-every-claude-code-session-phk">作者发布帖</a></p>

<p lang="en">In his November 29, 2026 release post, D’Erme says he tested SessionControl on Windows. macOS support is experimental, and he has yet to test it on a Mac. This workflow is based on his documentation, and Codex Venture has not run it. <a href="https://dev.to/gde03/life-calls-pause-every-claude-code-session-phk">Developer’s release post</a></p>
