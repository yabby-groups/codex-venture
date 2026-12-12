---
category: "coding"
summaryEn: "Cloud Agent usage and code review session counts may dip in reports starting December 10. Mark the cutoff before comparing adoption trends across reporting periods."
summaryZh: "从 12 月 10 日起，Copilot 的 Cloud Agent 用量和代码审查会话数可能下滑。跨期比较采用趋势前，先在看板上标出计数口径的切换日。"
tags: ["github-copilot", "usage-reporting"]
titleEn: "December 10 is the cutoff for GitHub Copilot’s new usage counts"
titleZh: "读 Copilot 用量报表，先标出 12 月 10 日"
editorial: {"score": 78, "tier": "standard", "audience": "adjacent"}
published: "2026-12-12T14:00:15+08:00"
sources: [{"title": "Improvements to GitHub Copilot usage reporting", "url": "https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga"}]
---
<p lang="zh-CN">如果团队的 GitHub Copilot 用量看板突然下滑，先在 2026 年 12 月 10 日标出统计口径切换点。GitHub 在 12 月 11 日的更新日志中说明，从 10 日的报表起，Cloud Agent 活跃用户只按实际使用过 Cloud Agent 的用户统计。代码审查也改为每次审查计一个会话，此前一次审查在后台跑了几个会话，报表就可能计几次。</p>

<p lang="en">If your GitHub Copilot usage dashboard shows a dip, mark December 10, 2026, as the date the counting rules changed. In its December 11 changelog, GitHub said that starting with December 10 reports, Cloud Agent active-user counts include only people who used Cloud Agent itself. Each code review also counts as one session. Previously, a single review could register several sessions if it ran that many behind the scenes.</p>

<p lang="zh-CN">12 月 10 日以前的数据保留原口径，跨过这个日期的周报、月报和 28 天滚动报表会混用两套计数。做趋势比较时，等旧数据滚出 28 天窗口，再选用同一口径的区间。过渡期间，一些用户的 AI 采用阶段也可能随旧数据退出窗口而调整。</p>

<p lang="en">Dates before December 10 retain the original counts, so weekly, monthly, and rolling 28-day reports that span the cutoff mix both methods. For trend comparisons, let the old data roll out of the 28-day window and compare periods measured under the same rules. Some users’ AI adoption phases may also shift as older activity leaves the window.</p>
