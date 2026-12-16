---
category: "coding"
summaryEn: "Cloud Agent Merge can now address selected human and Copilot review feedback and code scanning alerts, with policy controls for automatic rollout."
summaryZh: "云端 Agent Merge 新增处理审查意见和代码扫描警报的选项，仓库与组织可通过策略自动启用。"
tags: ["github-copilot", "pull-requests", "code-review"]
titleEn: "Copilot Agent Merge can now act on human PR reviews"
titleZh: "Copilot Agent Merge 现在可以处理人类 PR 审查意见"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-16T22:00:02+08:00"
sources: [{"title": "Agent Merge in the cloud adds review fixes and easier rollout", "url": "https://blog.github.com/changelog/2026-12-15-agent-merge-in-the-cloud-adds-review-fixes-and-easier-rollout-at-scale"}]
---
<p lang="zh-CN">GitHub 的云端 Agent Merge 现在可以尝试处理 pull request 上的人类审查意见、Copilot 审查意见和 GitHub Advanced Security 代码扫描警报。启用时可以选择哪些问题交给 Copilot 自动处理；此前它已能处理失败的 Actions 工作流和合并冲突。</p>

<p lang="en">GitHub’s cloud-based Agent Merge can now attempt to address human review feedback, Copilot review feedback, and GitHub Advanced Security code scanning alerts on pull requests. Users can choose which issue types Copilot handles automatically when enabling it. Agent Merge already handled failed Actions workflows and merge conflicts.</p>

<p lang="zh-CN">选定的问题出现时，Copilot 会在云端开发环境中开始修复，并在 PR 时间线发布进度更新；开发者也可以在合并区域跟踪进展。仓库管理员可以通过 PR 策略为仓库中符合条件的 PR 自动启用 Agent Merge，组织所有者则可以用一条策略覆盖多个仓库。</p>

<p lang="en">When a selected issue occurs, Copilot starts work in a cloud development environment and posts an update to the PR timeline; developers can also follow progress in the merge box. Repository administrators can use pull request policies to enable Agent Merge automatically for eligible PRs, while organization owners can apply one policy across multiple repositories.</p>
