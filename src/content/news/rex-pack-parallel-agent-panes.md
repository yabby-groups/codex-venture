---
category: "agents"
summaryEn: "rex-pack runs assistants such as Claude Code and Codex in separate Rex panes and returns their results to the conversation that delegated the work."
summaryZh: "rex-pack 让 Claude Code 和 Codex 等助手在各自的 Rex 窗格并行工作，再把结果送回发出委派的主对话。"
tags: ["rex", "coding-agents", "delegation"]
titleEn: "rex-pack gives Claude Code and Codex separate panes and one place to report back"
titleZh: "Claude Code 和 Codex 各开一个 Rex 窗格，结果自动回主对话"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-11-30T08:33:20+08:00"
sources: [{"title": "boundsj/rex-pack", "url": "https://github.com/boundsj/rex-pack"}]
---
<p lang="zh-CN">按 rex-pack 的 README，在 Rex 里发出委派后，Claude Code 和 Codex 可以各自在一个窗格里用原有登录并行工作。你可以去对应窗格看进度，两个助手的结果会自动回到发出委派的主对话，省去手动复制。<a href="https://github.com/boundsj/rex-pack">rex-pack 项目</a></p>

<p lang="en">According to the rex-pack README, a delegation from Rex can send Claude Code and Codex to separate panes, where they work in parallel under their existing sign-ins. You can follow their progress in the individual panes, and their results return automatically to the conversation that delegated the work. <a href="https://github.com/boundsj/rex-pack">rex-pack project</a></p>

<p lang="zh-CN">一种分工是让一个助手实现改动，同时让另一个梳理边界条件，等主对话收到两份结果再一起看。这套安排依赖已有的 Rex 环境和各助手的客户端与登录。项目采用 MIT 许可证，独立于 Rex 的开发商 Superlogical。本文依据项目 README，未运行验证。</p>

<p lang="en">One way to split the work is to have one assistant implement a change while the other maps out edge cases, then read both results in the main conversation. The setup depends on an existing Rex environment and each assistant’s client and sign-in. The MIT-licensed project is independent of Superlogical, the company behind Rex. This account is based on the README and was not runtime-tested.</p>
