---
category: "coding"
summaryEn: "Sortie’s author describes handing designated Jira tickets to Claude Code and returning them for review, using a small CSV fix as an example."
summaryZh: "Sortie 作者用一个 CSV 小修复说明，如何把指定 Jira 工单交给 Claude Code，再送回团队审核。"
tags: ["jira", "claude-code", "sortie"]
titleEn: "Sortie turns designated Jira tickets into work for Claude Code"
titleZh: "把指定 Jira 小工单交给 Claude Code，再送回团队审核"
type: "insights"
version: "作者于 2026-12-31 发布的资料；Claude Agent for Jira 当时处于测试阶段"
verified: "2027-01-02"
status: "current"
tested: false
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2027-01-02T04:08:16+08:00"
sources: [{"title": "From Jira Ticket to Pull Request with Claude Code", "url": "https://blog.serghei.pl/posts/from-jira-ticket-to-pull-request-with-claude-code"}]
---
<p lang="zh-CN">有些 Jira 工单的修复很小，交接却要占用开发者的注意力：建分支、盯着代理运行、推送代码、创建 PR，再移动工单。Sortie 作者 serghei_ 称，他开发这个工具来监听指定工单、启动 Claude Code，并在代理完成后把工单移到待审状态，让团队在审核环节接手。<a href="https://blog.serghei.pl/posts/from-jira-ticket-to-pull-request-with-claude-code">他的原文</a>以 CSV 导出时的字符编码问题为例：诊所团队是虚构的，但作者说他用文中的配置实际运行了示例工单。</p>

<p lang="en">Some Jira fixes are small, but their handoffs still demand attention: create a branch, watch the agent, push the code, open a PR, and move the ticket. Sortie author serghei_ says he built the tool to watch designated tickets, start Claude Code, and move tickets to review when the agent finishes, leaving the team to take over at review. <a href="https://blog.serghei.pl/posts/from-jira-ticket-to-pull-request-with-claude-code">His account</a> uses a CSV character-encoding problem as an example: the clinic team is fictional, though he says he ran the sample ticket using the configuration in the article.</p>

<p lang="zh-CN">这个思路适合先从描述清楚、结果容易验证的小任务讨论起；作者的例子把修复和测试都限定在一个明确问题上。选方案时，他也建议先看 Atlassian 的 Claude Agent for Jira：截至其文章撰写时，该产品处于测试阶段，需要 Jira Cloud，并能从指派的工单生成草稿 PR。Sortie 的实际效果、耗时和费用仍需结合团队环境评估；这里的判断依据是作者叙述，而非本站运行结果。</p>

<p lang="en">The approach is a useful starting point for discussing small tasks with clear descriptions and verifiable outcomes; the author’s example confines the fix and test to one specific problem. He also recommends considering Atlassian’s Claude Agent for Jira first: at the time he wrote, it was in beta, required Jira Cloud, and could produce a draft PR from an assigned ticket. Sortie’s results, time, and cost still need to be assessed in a team’s own environment. This account is based on the author’s description, not a test by our newsroom.</p>
