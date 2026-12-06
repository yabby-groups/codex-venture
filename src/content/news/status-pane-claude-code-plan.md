---
category: "coding"
summaryEn: "In Rex, a terminal pane shows the goal, open decisions, and checklist for a Claude Code session. You can also leave a request for the next turn."
summaryZh: "Rex 里的终端侧栏显示 Claude Code 的目标、待决定事项和步骤，还能把补充要求排到当前轮结束后。"
tags: ["status-pane", "claude-code", "rex"]
titleEn: "A terminal pane shows where Claude Code left off"
titleZh: "不用翻长对话，侧栏里就能看见 Claude Code 做到哪一步"
type: "insights"
version: "Documented Claude Code integration for Rex as of 2026-12-06"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-06T16:03:44+08:00"
sources: [{"title": "Show HN: Status Pane – steer your AI agent's plan in real-time via terminal pane", "url": "https://github.com/naorlov/status-pane"}]
---
<p lang="zh-CN">离开终端几分钟再回来，Nikita Orlov 的 status-pane 把接续 Claude Code 会话所需的三样东西放在旁边一栏：目标、等你决定的事项和步骤清单。Agent 用一个简短的 Markdown 文件维护它们，文件一更新，侧栏就重绘。</p>

<p lang="en">When you return to a Claude Code session after a few minutes away, Nikita Orlov’s status-pane puts three things alongside it: the goal, anything waiting on your decision, and a checklist. The agent maintains them in a short Markdown file, and the pane redraws when the file changes.</p>

<p lang="zh-CN">如果只是想知道进度，看一眼清单就够了。需要补一条要求时，可以直接在侧栏输入。按 README 的说明，忙碌的会话会在当前轮结束后收到它，空闲的会话会立即收到。文档展示的是 Rex 中启动 Claude Code 并打开侧栏的集成。本文依据该文档撰写，未运行验证。<a href="https://github.com/naorlov/status-pane">项目仓库</a></p>

<p lang="en">For a quick progress check, you can glance at the checklist. To add a request, type it into the pane. According to the README, a busy session receives it when the current turn ends, and an idle one receives it immediately. The documented integration launches Claude Code with the pane in Rex. We reviewed the documentation without running the integration. <a href="https://github.com/naorlov/status-pane">Project repository</a></p>
