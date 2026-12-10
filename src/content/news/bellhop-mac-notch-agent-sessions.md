---
category: "agents"
summaryEn: "Bellhop surfaces Claude Code and Codex sessions in the MacBook notch and jumps to their terminal tabs. Claude Code’s waiting indicator can lag after approval."
summaryZh: "Bellhop 在 MacBook 刘海处显示 Claude Code 和 Codex 的会话状态，可点回对应终端。Claude Code 的等待提示可能在审批后继续显示。"
tags: ["macos", "claude-code", "codex"]
titleEn: "Bellhop shows which coding agent needs you in the MacBook notch"
titleZh: "哪个编码 Agent 在等你？Bellhop 把会话状态放进 MacBook 刘海"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-11T00:00:53+08:00"
sources: [{"title": "HMetcalfeW/bellhop", "url": "https://github.com/HMetcalfeW/bellhop"}]
---
<p lang="zh-CN">同时开着几个 Claude Code 或 Codex 会话时，Bellhop 会在 MacBook 刘海处显示哪些会话还在工作、哪些在等你，以及它们正在问什么。点选一个会话可以跳到对应的终端标签。Hunter Metcalfe 的项目文档列出的系统要求是 macOS 14 或更新版本。首次从 Bellhop 跳到 Terminal 或 iTerm2 时，macOS 会请求「自动化」权限。</p>

<p lang="en">With several Claude Code or Codex sessions open, Bellhop uses the MacBook notch to show which sessions are working, which are waiting, and what they’re asking. Clicking a session takes you to its terminal tab. Hunter Metcalfe’s project documentation lists macOS 14 or later as a requirement. macOS requests Automation permission the first time Bellhop jumps to a session in Terminal or iTerm2.</p>

<p lang="zh-CN">有一种等待状态会比实际审批多停留一会儿。README 说明，Claude Code 在用户批准操作时不会立刻发送事件，Bellhop 可能要等该工具运行结束才更新状态。如果刚点过允许，终端仍是确认执行进度的地方。本文依据项目文档，未运行应用。<a href="https://github.com/HMetcalfeW/bellhop">Bellhop 仓库</a></p>

<p lang="en">One waiting indicator can outlast the approval itself. The README explains that Claude Code sends no event at the moment of approval, so Bellhop may keep showing that the session needs attention until the tool finishes. If you’ve already approved the action, check the terminal for progress. This coverage is based on the project documentation, without running the app. <a href="https://github.com/HMetcalfeW/bellhop">Bellhop repository</a></p>
