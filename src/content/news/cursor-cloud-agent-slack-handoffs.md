---
category: "coding"
summaryEn: "Teammates can steer the same Cloud Agent from a Slack thread. Cursor says the agent runs under a team account, with authorization and billing handled per user."
summaryZh: "同事可以在 Slack 线程里接手正在运行的 Cloud Agent。Cursor 称，共享入口的 Agent 由团队账户运行，授权和计费按参与操控的用户处理。"
tags: ["cursor", "cloud-agents", "slack"]
titleEn: "Cursor lets teammates steer the same Cloud Agent in Slack"
titleZh: "Cursor 允许同事在 Slack 里接手同一个 Cloud Agent"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-11T08:16:16+08:00"
sources: [{"title": "Multiplayer Agents Everywhere you Work", "url": "https://cursor.com/changelog/multiplayer-slack"}]
---
<p lang="zh-CN">Cursor 在 2026 年 12 月 7 日宣布，团队成员可以在 Slack 频道或线程里提及 @Build 启动 Cloud Agent。同事可以在同一线程给正在运行的 Agent 补充信息或调整方向。Agent 需要授权时，会在线程里向相应的人提出请求，并让频道里的人知道它在等什么。</p>

<p lang="en">On December 7, 2026, Cursor announced that teammates could start a Cloud Agent by mentioning @Build in a Slack channel or thread. Others in the thread can add context or redirect the agent while it works. When it needs authorization, it asks the relevant person in the thread and tells the channel what it is waiting for.</p>

<p lang="zh-CN">按 Cursor 公告，从 Slack 等共享入口启动的 Agent 由团队服务账户运行，发起人的个人密钥和文件不会挂载到 Agent 的虚拟机。授权、操作归属和计费则按参与操控的用户处理。公告没有说明，如果同事接手时某一步已经在运行，这一步的费用会算给谁。Automation 和 API 服务账户有单独的规则，继续使用为各自账户配置的团队凭证和 MCP 连接。<a href="https://cursor.com/changelog/multiplayer-slack">Cursor 更新公告</a></p>

<p lang="en">According to Cursor, agents launched from shared surfaces like Slack run under a team-owned service account, so the initiator’s personal secrets and files aren’t attached to the agent’s virtual machine. Authorization, attribution, and billing are handled per user as teammates steer the agent. The announcement leaves open who gets billed for a step already running when someone else takes over. Automation and API service accounts continue to use the team credentials and MCP connections configured for those accounts. <a href="https://cursor.com/changelog/multiplayer-slack">Cursor changelog</a></p>
