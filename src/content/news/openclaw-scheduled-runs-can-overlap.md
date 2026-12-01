---
category: "agents"
summaryEn: "OpenClaw 2026.11.13 lets accepted turns finish after a job edit and allows recurring runs to overlap. Give each run its own report file and deduplicate sends by edition and destination."
summaryZh: "OpenClaw 2026.11.13 让已接纳的回合在任务编辑后继续运行，也允许相邻轮次重叠。生成日报时，每轮单独保存文件，发送时按期次和目标频道去重。"
tags: ["openclaw", "scheduling", "automation"]
titleEn: "OpenClaw scheduled runs can now overlap. What happens to the daily report?"
titleZh: "OpenClaw 的定时任务可以重叠执行，日报怎么避免被覆盖？"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-01T10:00:11+08:00"
sources: [{"title": "openclaw 2026.11.13", "url": "https://github.com/openclaw/openclaw/releases/tag/v2026.11.13"}]
---
<p lang="zh-CN">OpenClaw 在 12 月 1 日发布了 2026.11.13。按项目发布说明，编辑定时任务时，调度器已经接纳的回合会继续执行。周期任务的下一轮也可以在上一轮结束前启动。假如两轮都往同一个 <code>latest.md</code> 写日报，较早启动的一轮可能最后写入，把较新的日报盖掉。<a href="https://github.com/openclaw/openclaw/releases/tag/v2026.11.13">发布说明</a></p>

<p lang="en">OpenClaw released 2026.11.13 on December 1. According to the release notes, editing a scheduled job lets a turn the scheduler has already accepted continue. The next recurring run can also start while the previous one is still finishing. If both runs write their daily report to <code>latest.md</code>, the earlier run could finish its write last and overwrite the newer report. <a href="https://github.com/openclaw/openclaw/releases/tag/v2026.11.13">Release notes</a></p>

<p lang="zh-CN">即使两轮生成的是同一期日报，也让每轮把报表日期和运行 ID 都写进文件名，避免相互覆盖。由发布步骤从该期已写完的文件中选定一份，再按报表日期和目标频道原子占位。只有成功占位的发布流程才发送，这样两个流程即使同时准备发送，也只有一个能取得发送资格。</p>

<p lang="en">Even if two runs generate the same edition, put both the report date and the run ID in each filename so the runs cannot overwrite each other’s output. Have the publishing step choose one completed file for that edition, then atomically claim the report date and destination channel as a pair. Only the publishing attempt that secures the claim sends the report, so two concurrent attempts cannot both proceed.</p>
