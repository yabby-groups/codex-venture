---
category: "coding"
summaryEn: "In Daniele Michelin’s Nextcloud workflow, the plain-text list lets you check that recurring meetings, overlaps, and overdue tasks make it into the briefing before you enable the AI rewrite."
summaryZh: "Daniele Michelin 的 Nextcloud 晨报保留了纯文本分支。打开 AI 摘要前，可以先在 Talk 里核对重复会议、撞会和逾期任务。"
tags: ["n8n", "nextcloud", "automation"]
titleEn: "An n8n morning briefing that flags meeting overlaps and overdue tasks before AI rewrites it"
titleZh: "先让 n8n 找出撞会和逾期，再请 AI 写晨报"
blocks: [{"kind": "notice", "text": {"en": "If you already have n8n connected to Nextcloud and Talk, use three known cases to check the briefing. With use_ai off, verify that a recurring meeting appears on the right day, two overlapping meetings are flagged, and an overdue task is listed. If you enable summarization, check the same cases in Talk and confirm that the overlap and overdue task appear near the top.", "zh": "如果你的 n8n 已经接好 Nextcloud 和 Talk，可以用三个已知案例验收晨报。先关闭 use_ai，在 Talk 里确认重复会议出现在正确的日期、两场撞会被标出、逾期任务在清单上。如果开启摘要，再核对同样三项，并确认撞会和逾期任务排在前面。"}, "title": {"en": "Check the plain-text briefing first", "zh": "先用三个案例验收纯文本晨报"}}]
type: "workflows"
version: "Daniele Michelin’s n8n × Nextcloud Episode 1, December 4, 2026"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-05T16:03:47+08:00"
sources: [{"title": "n8n Nextcloud #1: the morning briefing from calendar and tasks, straight into Talk", "url": "https://dev.to/mikweb2025design/n8n-x-nextcloud-1-the-morning-briefing-from-calendar-and-tasks-straight-into-talk-1lb"}]
---
<p lang="zh-CN">Daniele Michelin 的 Nextcloud 晨报先由 n8n 找出撞会和逾期事项，再请 AI 把清单压成五行。关闭摘要开关，或消息生成节点没有拿到 AI 文本时，流程就用同一份清单作为发往 Nextcloud Talk 的消息。这样可以先核对日程和任务是否选对，再检查改写有没有漏掉重点。<a href="https://dev.to/mikweb2025design/n8n-x-nextcloud-1-the-morning-briefing-from-calendar-and-tasks-straight-into-talk-1lb">Daniele Michelin 的流程说明</a></p>

<p lang="en">Daniele Michelin’s Nextcloud briefing uses n8n to flag overlapping meetings and overdue tasks before asking AI to condense the list into five lines. When summarization is off, or the message step has no AI text, the workflow uses the same list for the Nextcloud Talk message. That gives you a way to check which events and tasks made it into the list before checking what survived the rewrite. <a href="https://dev.to/mikweb2025design/n8n-x-nextcloud-1-the-morning-briefing-from-calendar-and-tasks-straight-into-talk-1lb">Daniele Michelin’s workflow write-up</a></p>

<p lang="zh-CN">原方案按工作流时区在工作日 07:30 启动。n8n 算出当天的起止时间，通过 CalDAV 导出日程，并用 <code>expand=1</code> 取得当天实际发生的重复场次。另一条请求用 <code>componentType=VTODO</code> 读取任务。等两路数据都到齐，流程按时间排列会议、标出重叠，并保留当天到期、已经逾期或标为重要的任务。</p>

<p lang="en">The documented workflow starts at 7:30 a.m. on weekdays in its configured time zone. n8n calculates the day’s start and end, then exports the calendar through CalDAV with <code>expand=1</code> to include recurring events that fall on that day. A separate request reads tasks with <code>componentType=VTODO</code>. Once both responses arrive, the workflow sorts meetings by time, flags overlaps, and keeps tasks due today, overdue, or marked important.</p>

<p lang="zh-CN">开启 <code>use_ai</code> 后，流程把整理好的清单发给 OpenAI 兼容端点，请它把撞会和逾期事项放在前面。消息节点选取摘要或纯文本清单，再通过 Talk 的 OCS 聊天接口发到选定房间。</p>

<p lang="en">With <code>use_ai</code> enabled, the workflow sends the prepared list to an OpenAI-compatible endpoint and asks it to put overlaps and overdue tasks first. The message step selects the summary or the plain list and sends it to the chosen room through Talk’s OCS chat API.</p>
