---
category: "coding"
summaryEn: "Enterprise and organization reports now show per-user PR creation, review, and merge counts, with separate fields for work involving Copilot."
summaryZh: "企业和组织现在可以通过 Copilot 用量 API 按人查看 PR 创建、评审和合并活动，并用子计数识别 Copilot 参与的部分。"
tags: ["github-copilot", "pull-requests", "usage-metrics"]
titleEn: "Copilot usage reports credit agent-created PRs to the person who started the agent"
titleZh: "Copilot 逐用户报表把代理创建的 PR 计给启动它的人"
editorial: {"score": 69, "tier": "standard", "audience": "vertical"}
published: "2026-12-05T16:00:22+08:00"
sources: [{"title": "Copilot usage metrics API adds user pull request activity", "url": "https://blog.github.com/changelog/2026-12-04-copilot-usage-metrics-api-adds-pull-request-activity-to-user-reports"}]
---
<p lang="zh-CN">你启动 Copilot cloud agent，它开出的 PR 会计入你名下的 total_created，同时也计入其中的子项 total_created_by_copilot。GitHub 12 月 4 日公布，企业和组织的 Copilot 用量 API 已在逐用户 1 日和 28 日报表中加入 pull_requests。按人展示创建量时，把这两个数放在一起，就能看出总数里有多少来自代理。</p>

<p lang="en">If you start Copilot cloud agent and it opens a pull request, that PR counts toward your total_created and its subset, total_created_by_copilot. GitHub announced on December 4 that enterprise and organization customers now get a pull_requests object in the API’s 1-day and 28-day user reports. Put the counts side by side to see how much of a user’s creation total came from the agent.</p>

<p lang="zh-CN">评审字段有两个方向。total_reviewed 统计该用户评审过的他人 PR，total_reviewed_by_copilot 统计该用户名下由 Copilot code review 评审的 PR。合并总数也附有两个子项，分别统计由 cloud agent 创建和经 Copilot code review 评审的 PR。访问报表需要启用 Copilot 用量指标策略，调用者还需具备相应角色或指标查看权限。<a href="https://blog.github.com/changelog/2026-12-04-copilot-usage-metrics-api-adds-pull-request-activity-to-user-reports">GitHub 更新日志</a></p>

<p lang="en">Review counts run in two directions. The total_reviewed field counts other people’s PRs the user reviewed, while total_reviewed_by_copilot counts the user’s PRs that Copilot code review reviewed. The merge total also has separate subsets for PRs created by cloud agent and PRs reviewed by Copilot code review. Access requires the Copilot usage metrics policy to be enabled and a qualifying role or metrics-view permission. <a href="https://blog.github.com/changelog/2026-12-04-copilot-usage-metrics-api-adds-pull-request-activity-to-user-reports">GitHub changelog</a></p>
