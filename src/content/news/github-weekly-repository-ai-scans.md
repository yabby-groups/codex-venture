---
category: "coding"
summaryEn: "Repository teams can schedule weekly AI scans, but each run consumes credits and may be skipped if an on-demand scan is still running."
summaryZh: "仓库团队可以安排每周 AI 扫描；每次运行都会消耗额度，若按需扫描尚未结束，计划扫描还会跳过。"
tags: ["github", "security", "ai-scan"]
titleEn: "GitHub adds weekly repository AI scans, with credit costs and a skip rule"
titleZh: "GitHub 仓库 AI 扫描支持每周自动运行，启用前要留意额度和跳过规则"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-17T22:00:49+08:00"
sources: [{"title": "Weekly scheduled AI scans for repositories", "url": "https://blog.github.com/changelog/2026-12-16-code-scanning-automatic-triggers-for-full-repo-ai-scans-public-preview"}]
---
<p lang="zh-CN">GitHub 的仓库 AI Scan 现在可以每周自动扫描默认分支。对于维护多个仓库的团队，这省去了逐次手动启动扫描的工作，但每次扫描都会消耗 Code Security AI credits；使用 GitHub 托管 runner 时，还会消耗 Actions 分钟数。</p>

<p lang="en">GitHub’s repository AI Scan can now run automatically each week on the default branch. Teams no longer have to start every scan by hand, but each run consumes Code Security AI credits and, when using GitHub-hosted runners, Actions minutes.</p>

<p lang="zh-CN">该功能目前面向 GitHub Team 和 Enterprise Cloud 开放公开预览，Enterprise Server 不支持。仓库启用 AI Scan 后，仓库管理员或安全经理可在仓库设置中开启周计划，也可通过仓库级 REST API 将 <code>scheduled_repository_scan</code> 设为 enabled 或 disabled。</p>

<p lang="en">The feature is in public preview for GitHub Team and Enterprise Cloud; it is unavailable on Enterprise Server. Once AI Scan is enabled for a repository, repository administrators and security managers can turn on the weekly schedule in repository settings. The repository-level REST API also accepts enabled or disabled for <code>scheduled_repository_scan</code>.</p>

<p lang="zh-CN">首次计划扫描不一定立即运行；完成后，后续扫描固定在每周同一时间。若计划时间到来时按需扫描仍在运行，当周计划扫描会跳过。需要更早结果时可以手动扫描，手动运行不会改变周计划；代码扫描页面会显示上次扫描方式和下次计划时间。</p>

<p lang="en">The first scheduled scan may not run immediately. Once it completes, subsequent scans run at the same day and time each week. If an on-demand scan is still running when a scheduled scan is due, that scheduled run is skipped. A manual scan can provide results sooner without changing the weekly schedule; the code scanning page shows how the last scan was triggered and when the next one is due.</p>
