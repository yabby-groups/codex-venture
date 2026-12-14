---
category: "coding"
summaryEn: "The dev-skills author found two published posts missing from his local log and a reach metric stuck at its original value. Reconcile your post list and refresh the figures before using them to plan what to write next."
summaryZh: "dev-skills 作者发现，本地日志漏了两篇已发布文章，还留着一个过期的触达指标。让 Agent 用数据安排下一篇之前，先对齐文章清单，再刷新会影响选题的数字。"
tags: ["dev-to", "analytics", "publishing"]
titleEn: "Before your writing agent picks the next topic, check which posts it counted"
titleZh: "让写作 Agent 安排下一篇前，先查它漏没漏文章"
type: "workflows"
version: "dev-skills 作者 2026-12-12 公开排查记录"
verified: "2026-12-14"
status: "current"
tested: false
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-14T08:00:47+08:00"
sources: [{"title": "106 stars in 24 days: nine skills for dev.to", "url": "https://dev.to/naheel0/106-stars-in-24-days-nine-skills-for-devto-2lf"}]
---
<p lang="zh-CN">Naheel Muhammed 维护的 dev.to 分析脚本漏看了 7 篇文章中的 2 篇。按他在 12 月 12 日记录的排查过程，脚本逐行读取本地 <code>log.md</code>，而两篇已经有浏览量的文章根本没有进日志。他看到平台仪表盘和本地记录对不上，才发现这两篇一直没进入分析。</p>

<p lang="en">Naheel Muhammed’s dev.to analytics script missed two of his seven posts. In his December 12 write-up, he traced the gap to <code>log.md</code>. The script read the local file row by row, and two published posts with views had never made it into the log. He spotted the gap when the platform dashboard disagreed with his records.</p>

<p lang="zh-CN">在让 Agent 根据数据建议下一篇写什么之前，先按同一时间范围打开平台的已发布清单和本地日志，用文章链接逐篇匹配。把平台有、日志里缺的文章补进去，再确认分析输入里确实出现了这些文章。只对总篇数会漏掉一种情况：日志里的一条重复记录正好抵消了一篇漏记的文章。</p>

<p lang="en">Before asking an agent what to write next, open the platform’s published-post list and your local log for the same date range. Match posts by URL, add any missing entries, and check that those posts appear in the analysis input. Comparing totals alone can hide a missing post if the log also contains a duplicate.</p>

<p lang="zh-CN">清单对齐后，再查真正会影响选题的指标。Muhammed 还发现，一篇文章的触达倍数已从 0.9 倍升到 1.3 倍，日志却仍保留第一次写入的值。给分析输入标上采集时间，用最近一次成功取回的数值更新这些指标。某项刷新失败时，标出它沿用的是哪天的数据，再决定要不要让它参与下一篇的选题。</p>

<p lang="en">Once the lists match, check the figures that will inform the next assignment. Muhammed also found that one post’s reach multiple had risen from 0.9× to 1.3× while the log still held its initial value. Date the data in your analysis input and update those figures with the latest successful fetch. If a refresh fails, mark the date of the value you carried forward before deciding whether to use it to pick your next topic.</p>
