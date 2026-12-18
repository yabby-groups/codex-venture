---
category: "coding"
summaryEn: "A counting fix can make Copilot usage totals look lower. Here are the affected fields and dates to mark before comparing reports."
summaryZh: "一次计数修正可能让 Copilot 使用量总计看起来下降。对比报表前，先标记受影响的字段和日期。"
tags: ["github-copilot", "vs-code", "usage-metrics"]
titleEn: "Copilot usage totals may fall after a VS Code agent counting fix"
titleZh: "Copilot 用量报表下降？先看 VS Code Agent 的计数修正"
editorial: {"score": 63, "tier": "standard", "audience": "adjacent"}
published: "2026-12-18T18:00:38+08:00"
sources: [{"title": "Corrected VS Code agent counts in Copilot usage metrics", "url": "https://blog.github.com/changelog/2026-12-17-corrected-vs-code-agent-counts-in-copilot-usage-metrics"}]
---
<p lang="zh-CN">如果团队的 GitHub Copilot 使用量报表突然下降，先检查日期：GitHub 修复了 Visual Studio Code 中 Agent 编辑被重复计数的问题。从 2026 年 12 月 11 日的报表起，每次编辑只在 <code>agent_edit</code> 下计一次；此前同一编辑还会计入 <code>chat_panel_agent_mode</code>，部分编辑也被算作提示词。</p>

<p lang="en">If your team’s GitHub Copilot usage reports suddenly show a drop, check the dates first. GitHub fixed a bug that counted agent edits in Visual Studio Code twice. Starting with reports for December 11, 2026, each edit is counted once under <code>agent_edit</code>; previously, the same edit was also counted under <code>chat_panel_agent_mode</code>, and some edits were counted as prompts.</p>

<p lang="zh-CN">因此，<code>chat_panel_agent_mode</code> 下的新增和删除行数、用户发起的交互次数及相应总量会下降，<code>agent_edit</code> 下的行数则大致不变。修正覆盖企业、组织和用户的单日及 28 天报表；约 9 月中旬至 12 月 10 日的数据不会回填，28 天报表以及周、月总量在旧数据移出统计窗口前会混用两种口径。实际使用情况和账单不受影响，比较修正前后的数字时应标记这一断点。</p>

<p lang="en">As a result, lines added and deleted and user-initiated interactions under <code>chat_panel_agent_mode</code>, as well as the corresponding overall totals, will fall. Line counts under <code>agent_edit</code> should stay roughly the same. The correction covers one-day and 28-day enterprise, organization, and user reports. Data from around mid-September through December 10 will not be restated, so 28-day reports and weekly and monthly totals will mix the two counting methods until older data ages out. Actual usage and billing are unaffected; mark the break when comparing figures across the change.</p>
