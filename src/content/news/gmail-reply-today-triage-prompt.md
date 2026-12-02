---
category: "agents"
summaryEn: "Ask your Gmail assistant for a shortlist of threads that need your reply today, then spot-check the threads it left out."
summaryZh: "让已能读取 Gmail 的助手列出今天该回的邮件和理由，再从没上榜的线程里抽查它漏了谁。"
tags: ["gmail", "email-triage", "prompts"]
titleEn: "A Gmail prompt for finding who needs a reply today"
titleZh: "让 Gmail 助手列出今天该回谁，再查查它漏了谁"
blocks: [{"code": "检查从昨天到现在收到新邮件的 Gmail 线程。列出今天需要我亲自回复的线程。跳过常规简报和收据。每条给出发件人、主题和一句具体理由，说明今天为何要回。判断不准的线程单独列为「待我确认」。只输出清单。\n\nCheck Gmail threads that received a new message since yesterday. List the threads where I personally owe a reply today. Skip routine newsletters and receipts. For each thread, give the sender, subject, and one specific reason it needs a reply today. Put uncertain threads in a separate “Needs my review” section. Return only the list.", "file": "", "kind": "code", "language": "text", "title": {"en": "Copy the prompt in your preferred language", "zh": "任选一种语言复制提示词"}}]
type: "prompts"
version: "For assistants with existing Gmail read access, adapted from the 2026-12-01 VibeSide Studios account"
verified: "2026-12-02"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-02T08:05:03+08:00"
sources: [{"title": "I stopped triaging my inbox and started delegating it to a Telegram bot", "url": "https://dev.to/vibeside_studios_ce45efb8/i-stopped-triaging-my-inbox-and-started-delegating-it-to-a-telegram-bot-47c8"}]
---
<p lang="zh-CN">每天分拣邮件时，可以先让已经能读取 Gmail 的助手交一张「今天该回谁」的清单。VibeSide Studios 在 12 月 1 日记录了他们通过 Telegram 做晨间分拣的用法。作者请助手看从昨天起的邮件，略过简报和收据，并为每条候选说明理由。一封客户深夜发来的一行短邮件就可能排在几十封往返的邮件列表线程前面。这是作者描述的使用体验。<a href="https://dev.to/vibeside_studios_ce45efb8/i-stopped-triaging-my-inbox-and-started-delegating-it-to-a-telegram-bot-47c8">VibeSide Studios 原文</a></p>

<p lang="en">For a first pass at inbox triage, ask an assistant that already reads your Gmail for a list of people you owe a reply today. In a December 1 write-up, VibeSide Studios described doing this in Telegram. Their morning request covers mail since yesterday, skips newsletters and receipts, and returns a reason beside each suggested reply. In their account, a late-night one-liner from a client can rank above a busy mailing-list thread. <a href="https://dev.to/vibeside_studios_ce45efb8/i-stopped-triaging-my-inbox-and-started-delegating-it-to-a-telegram-bot-47c8">VibeSide Studios’ write-up</a></p>

<p lang="zh-CN">第一次试完，打开清单里排在前面的几封，核对最新一封邮件是否真的在等你，以及今天这个时间点有没有依据。再从没上榜的线程里抽查几封，尤其是主题看起来像通知、正文却可能有回复请求的邮件。把漏掉的待回复事项记下来。如果反复漏的是同一类邮件，比如老线程里新出现的客户追问，下次就在提示里点名让助手检查。</p>

<p lang="en">After the first run, open a few of the top threads. Check whether the latest message actually needs an answer from you and what makes it due today. Then sample a few omitted threads, especially ones whose subject looks like a notification but whose body may ask for a reply. Note any missed requests. If the misses follow a pattern, such as new client follow-ups in old threads, name that pattern in your next prompt.</p>
