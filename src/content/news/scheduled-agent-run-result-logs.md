---
category: "coding"
summaryEn: "Log an outcome for each scheduled run so a quiet morning can mean a completed check. Add a start entry when you need to investigate runs that never recorded an outcome."
summaryZh: "给每个预定时段留一条结果，早上没看到产物时，就能查出是检查后无事可做，还是这一轮需要排查。"
tags: ["agents", "automation", "logging"]
titleEn: "No drafts overnight? Check the scheduled agent’s run log"
titleZh: "昨晚的定时 Agent 没留草稿，先查这一轮的日志"
type: "workflows"
version: "Scheduler-agnostic workflow based on the 2026-12-05 write-up"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-06T04:01:47+08:00"
sources: [{"title": "Building your first scheduled agent worker, step by step", "url": "https://dev.to/atajostudio/building-your-first-scheduled-agent-worker-step-by-step-3aoh"}]
---
<p lang="zh-CN">早上没看到昨晚的客服回复草稿，先按预定运行时间查日志。Atajo Studio 在定时 Agent 的文章里建议，每次运行都留一行结果，检查后无事可做也要记。这样，草稿箱为空时，你还能知道 Agent 是否查过新邮件。<a href="https://dev.to/atajostudio/building-your-first-scheduled-agent-worker-step-by-step-3aoh">Atajo Studio 原文</a></p>

<p lang="en">If yesterday’s overnight job left no support drafts, look up the scheduled run in the log. Atajo Studio recommends writing one result line per run, even when the worker checks its inputs and finds nothing to do. An empty drafts folder then leaves you with something else to check. <a href="https://dev.to/atajostudio/building-your-first-scheduled-agent-worker-step-by-step-3aoh">Atajo Studio’s write-up</a></p>

<p lang="zh-CN">先定义这一轮怎样算做完，例如检查新客服邮件并保存需要的草稿。然后在日志里按预定时段记结果。保存完草稿记「成功」，查完发现没有需要处理的邮件记「无变化」，遇到权限或配额问题而中断则记「失败」和原因。次日按排程对照日志，缺少结果的时段也要排查。</p>

<p lang="en">Define what counts as done for one run, such as checking new support emails and saving any drafts they need. Record the outcome against its scheduled slot. Use “success” when the drafts are saved, “no change” when the check finds nothing to act on, and “failed” with a reason when a permissions or quota issue cuts the run short. The next morning, compare the schedule with the log and investigate any slot with no result.</p>

<p lang="zh-CN">如果还想区分「没启动」和「启动后没写完结果」，可以再为同一时段记一条启动记录。有启动记录却没结果，就查执行过程。两条都缺时，先去调度器查有没有触发。这是在原文逐轮记结果的做法上增加的诊断步骤，实际能定位到哪一步，取决于调度器和日志记录留下了什么。</p>

<p lang="en">If you also need to distinguish a missed launch from a run that stopped before logging its result, add a start entry for the same slot. A start entry with no result points you to the execution itself. If both entries are missing, check the scheduler’s trigger history first. This extends the source’s per-run logging advice, and the diagnosis depends on what the scheduler and logs captured.</p>
