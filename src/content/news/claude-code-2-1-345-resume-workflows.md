---
category: "coding"
summaryEn: "If a multi-agent run fails or you stop it manually, you can resume it from the workflow list and skip work that already finished."
summaryZh: "多 Agent 任务失败或被手动停止后，可以从工作流列表恢复，省去已完成部分的重跑。"
tags: ["claude-code", "workflows"]
titleEn: "Claude Code can resume workflows and skip agents that finished"
titleZh: "Claude Code 可恢复中断的工作流，跳过已完成的 Agent"
editorial: {"score": 65, "tier": "standard", "audience": "core"}
published: "2026-12-11T10:00:13+08:00"
sources: [{"title": "v2.1.345", "url": "https://github.com/anthropics/claude-code/releases/tag/v2.1.345"}]
---
<p lang="zh-CN">Claude Code v2.1.345 为失败或手动停止的多 Agent 工作流加了恢复入口。打开 <code>/workflows</code>，按 <code>p</code> 即可恢复。根据 Anthropic 的发布说明，已经完成任务的 Agent 会被跳过。</p>

<p lang="en">Claude Code v2.1.345 adds a way to resume multi-agent workflows that failed or were stopped manually. Open <code>/workflows</code> and press <code>p</code>. Anthropic’s release notes say agents that already finished are skipped.</p>
