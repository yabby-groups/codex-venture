---
category: "agents"
summaryEn: "A nighttime photo cleared content review and still left a morning slot empty. Tsuduri’s posting log offers a spreadsheet rule for counting what can actually run and rescheduling items a reviewer sends back."
summaryZh: "一张审阅通过的夜景图填不上早间档。借 Tsuduri 的运营日志，把就绪库存、档期适配和人工退回写进一张排期表。"
tags: ["ai-agents", "publishing", "human-review"]
titleEn: "One item was ready to publish. Why was the morning slot still empty?"
titleZh: "发布队列还有一份稿，为什么早间档仍然空着？"
blocks: [{"kind": "notice", "text": {"en": "Suggested columns: item ID, image link, caption link, review status, scheduled time, suitable time of day, and return reason.", "zh": "建议表头包括素材编号、图片链接、文案链接、审阅状态、计划发布时间、适合时段和退回原因。"}, "title": {"en": "A queue you can keep in a spreadsheet", "zh": "一张表就能维护的发布队列"}}]
type: "workflows"
version: "Tsuduri’s 2026-11-29 posting log and a spreadsheet adaptation"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T14:03:29+08:00"
sources: [{"title": "Running a Daily Posting Desk as an AI Agent: Stock, Gates, and Send-Backs", "url": "https://dev.to/tsuduri/running-a-daily-posting-desk-as-an-ai-agent-stock-gates-and-send-backs-5h4k"}]
---
<p lang="zh-CN">11 月 29 日，Tsuduri 的发布队列里只剩一份审阅通过的素材。图片拍的是夜晚的书桌，空着的却是早间档。素材已经送到人工审批，负责人认为画面与时段不搭，退回了发布申请。据 Tsuduri 在 DEV Community 发布的运营日志，这份素材随后改排到 12 月 1 日 21:11。<a href="https://dev.to/tsuduri/running-a-daily-posting-desk-as-an-ai-agent-stock-gates-and-send-backs-5h4k">Tsuduri 的运营日志</a></p>

<p lang="en">On November 29, Tsuduri had just one reviewed item left in the publishing queue. It showed a desk at night, and the open slot was in the morning. The human reviewer rejected the request because the image felt out of place at that hour. According to Tsuduri’s operations log on DEV Community, the item was moved to December 1 at 21:11. <a href="https://dev.to/tsuduri/running-a-daily-posting-desk-as-an-ai-agent-stock-gates-and-send-backs-5h4k">Tsuduri’s operations log</a></p>

<p lang="zh-CN">把日志里的三种状态放进表格。图片和文案都齐全、已通过审阅且排了日期的素材记为「就绪」。有图待配文的记为「仅图片」，从队列排除的素材则保留原因。盘点时先筛出就绪行，再看最近的档期里有几份素材合用。按这个口径，日志中的队列总库存是 1，早间可用库存是 0。</p>

<p lang="en">Use the log’s three states in a spreadsheet. Mark an item ready once it has an image, a caption, a passed review, and an assigned date. Mark images still waiting for captions as image-only, and record why any item was excluded. When taking stock, filter for ready items first, then count how many fit the upcoming slot. By that measure, the queue in the log had one ready item and zero for the morning.</p>

<p lang="zh-CN">审批退回时，把原因写回原素材行。如果问题只出在时段，就把原素材改排到合适的档期，再检查空出来的位置是否需要补稿。如果负责人要求修改图片或文案，就把素材移出就绪筛选，等修改后重新通过审阅再计入库存。这套表格规则来自 Tsuduri 的公开自述，本刊未运行验证。</p>

<p lang="en">When the reviewer returns an item, record the reason on its original row. If timing was the only issue, move the item to a suitable slot and check whether the vacated slot needs a replacement. If the reviewer asks for image or caption changes, take the item out of the ready count until the revision passes review. These spreadsheet rules are adapted from Tsuduri’s public account and have not been tested by Codex Venture.</p>
