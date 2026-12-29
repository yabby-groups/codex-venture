---
category: "agents"
summaryEn: "The release addresses subagent recovery after Gateway restarts, scheduled runs due during startup, and the first message in long-chat summaries."
summaryZh: "新版本修复网关重启后的子代理恢复、启动期间到期的定时任务，以及长对话摘要丢失首条消息的问题。"
tags: ["openclaw", "agents", "automation"]
titleEn: "OpenClaw fixes subagent recovery after Gateway restarts"
titleZh: "OpenClaw 修复网关重启后的子代理恢复"
editorial: {"score": 57, "tier": "standard", "audience": "core"}
published: "2026-12-29T10:00:47+08:00"
sources: [{"title": "openclaw 2026.12.22", "url": "https://github.com/openclaw/openclaw/releases/tag/v2026.12.22"}]
---
<p lang="zh-CN">OpenClaw v2026.12.22 针对常驻助手的中断恢复做了几项修复：Gateway 重启后，正在运行的子代理可以恢复并交付结果；启动期间到期的周期自动化任务也不再被跳过。</p>

<p lang="en">OpenClaw v2026.12.22 includes fixes for interruptions to a persistent assistant: running subagents can resume and deliver their results after a Gateway restart, and recurring automations due during startup are no longer skipped.</p>

<p lang="zh-CN">这个版本还会在长对话摘要中保留第一条消息，并在分叉对话时保留改写后的历史。依赖定时任务或子代理的用户可以在升级后检查自己的重启与任务交付流程；这些变化来自 12 月 28 日发布的版本说明，具体工作流仍需自行验证。</p>

<p lang="en">The release also preserves the first message when a long conversation is summarized and retains rewritten history when a conversation is forked. Users who rely on scheduled tasks or subagents can check their restart and delivery workflows after upgrading. These changes are described in the release notes published on December 28; individual workflows still need their own verification.</p>
