---
category: "coding"
summaryEn: "If you resumed a Claude Code session and found messages missing after the process was killed mid-response, v2.1.340 addresses that specific failure."
summaryZh: "如果 Claude Code 在回答途中被终止，重新打开原会话时发现少了消息，v2.1.340 修复的正是这类故障。"
tags: ["claude-code", "session-recovery"]
titleEn: "Claude Code v2.1.340 fixes missing messages when resuming interrupted sessions"
titleZh: "Claude Code v2.1.340 修复回答中断后恢复会话时的消息缺失"
editorial: {"score": 61, "tier": "standard", "audience": "core"}
published: "2026-12-09T10:00:35+08:00"
sources: [{"title": "v2.1.340", "url": "https://github.com/anthropics/claude-code/releases/tag/v2.1.340"}]
---
<p lang="zh-CN">Claude Code 回答到一半时，进程如果被终止，恢复同一会话后有时会少几条消息。Anthropic 在 2026 年 12 月 8 日（UTC）发布的 v2.1.340 中修复了这类会话恢复故障。</p>

<p lang="en">If the Claude Code process was killed mid-response, some messages could be missing when you resumed the same conversation. Anthropic fixed that session recovery bug in v2.1.340, released December 8, 2026 (UTC).</p>

<p lang="zh-CN">如果你是在旧版遇到这个症状，可以把 v2.1.340 作为升级目标。发布说明没有交代升级能否找回此前已经缺失的消息。<a href="https://github.com/anthropics/claude-code/releases/tag/v2.1.340">官方发布说明</a></p>

<p lang="en">If you hit this symptom on an older version, v2.1.340 is the release to upgrade to for the fix. The release notes leave open whether updating can recover messages that were already missing. <a href="https://github.com/anthropics/claude-code/releases/tag/v2.1.340">Official release notes</a></p>
