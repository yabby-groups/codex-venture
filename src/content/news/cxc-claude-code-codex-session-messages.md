---
category: "coding"
summaryEn: "The cxc project describes passing reviews and questions between Claude Code and Codex, with limits on registration and machines."
summaryZh: "cxc 让 Claude Code 和 Codex 会话交换审查意见与问题，但只支持同机单用户，并有首次注册限制。"
tags: ["claude-code", "codex", "coding-agents"]
titleEn: "Have Claude Code and Codex exchange reviews on one machine"
titleZh: "让 Claude Code 和 Codex 在同一台机器上交换审查意见"
type: "insights"
version: "README 截至 2026-12-18"
verified: "2026-12-19"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-19T04:05:15+08:00"
sources: [{"title": "Cxc lets Claude Code and Codex work on a task together", "url": "https://github.com/dims/cxc"}]
---
<p lang="zh-CN">让 Claude Code 写代码、再请 Codex 提意见时，<a href="https://github.com/dims/cxc">cxc</a> 的 README 描述了一种省去窗口间复制粘贴的方式：由工具在两个会话之间转交消息。项目还列出了交换方案意见、分工开发和交接测试任务等用法。</p>

<p lang="en">When Claude Code writes a change and Codex reviews it, <a href="https://github.com/dims/cxc">cxc</a> can carry messages between the sessions instead of requiring the user to copy and paste between windows, according to its README. The project also describes asking for a second opinion on a plan, splitting work, and handing off a test run.</p>

<p lang="zh-CN">这个协作范围有明确边界：cxc 只用于同一台机器上的单个用户，不能连接不同机器。README 还说明，Codex 会话首次使用 <code>session_list</code> 或 <code>session_send</code> 后，其他会话才能看到它；如果机器上没有运行 Claude Code 会话，第一个 Codex 会话无法注册。项目采用 Apache-2.0 许可证；以上是资料研究，本站未运行验证。</p>

<p lang="en">The collaboration has specific limits: cxc works for one user on one machine and does not connect machines. The README also says other sessions see a Codex session only after its first use of <code>session_list</code> or <code>session_send</code>, and the first Codex session cannot register if no Claude Code session is running on the machine. The project is Apache-2.0 licensed. This is a documentation-based account; we did not run it.</p>
