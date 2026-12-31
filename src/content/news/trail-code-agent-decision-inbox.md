---
category: "coding"
summaryEn: "Trail-code describes an inbox for finding Claude Code and Codex sessions waiting on a human decision, with shared sessions for involving teammates."
summaryZh: "Trail-code 用一个收件箱汇总等待人做决定的 Claude Code 和 Codex 会话，也支持邀请队友进入共享会话。"
tags: ["claude-code", "codex", "coding-agents"]
titleEn: "Trail-code puts waiting coding-agent decisions in one inbox"
titleZh: "多个编码代理都在等你？Trail-code 把待决事项放进一个收件箱"
type: "insights"
version: "README reviewed 2026-12-31"
verified: "2026-12-31"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-31T12:06:50+08:00"
sources: [{"title": "Show HN: Run 5x as many Claude Code sessions as you currently do", "url": "https://github.com/trailhq/Trail-Code"}]
---
<p lang="zh-CN">同时开着几个编码会话时，最容易错过的可能是某个代理停下来等你的决定。Trail-code 的 README 介绍了一个收件箱：输入 <code>/inbox</code>，查看 Claude Code 和 Codex 会话中哪些正在等待，以及它们需要什么；回答后，相应会话继续运行。</p>

<p lang="en">With several coding sessions open, it is easy to miss an agent waiting for a decision. Trail-code’s README describes an inbox accessed with <code>/inbox</code> that shows which Claude Code and Codex sessions are waiting and what they need; once answered, the corresponding session continues.</p>

<p lang="zh-CN">README 的演示把问题、权限请求和计划放在同一处，并展示处理问题后会话继续的过程。它也描述了邀请队友加入实时共享会话的方式，适合需要另一人拍板的情况。这些是项目文档和演示所描述的工作流，本文未实际运行或验证吞吐量。项目采用 MIT 许可证；详见<a href="https://github.com/trailhq/Trail-Code">官方仓库</a>。</p>

<p lang="en">The README’s demo brings questions, permission requests, and plans together, showing sessions continuing after questions are resolved. It also describes bringing a teammate into a live shared session when someone else needs to decide. This is the workflow described in the project’s documentation and demo; it has not been run or benchmarked for this article. The project uses the MIT license. See the <a href="https://github.com/trailhq/Trail-Code">official repository</a>.</p>
