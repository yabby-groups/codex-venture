---
category: "coding"
summaryEn: "Repository admins can now keep Copilot’s low-severity suggestions out of pull requests while leaving code review enabled. Check recent PRs to see which comments your team would miss."
summaryZh: "仓库管理员现在可以保留 Copilot 代码审查，同时让低严重度建议不出现在 PR 里。调档前翻几条近期 PR，就能判断哪些建议值得保留。"
tags: ["github-copilot", "code-review", "pull-requests"]
titleEn: "GitHub Copilot can now skip low-severity PR comments"
titleZh: "GitHub Copilot 现在可以少发低严重度 PR 评论"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-10T08:12:49+08:00"
sources: [{"title": "Severity filters for GitHub Copilot code review", "url": "https://blog.github.com/changelog/2026-12-09-filter-comments-by-severity-in-copilot-code-review-ga"}]
---
<p lang="zh-CN">GitHub 于 12 月 9 日将 Copilot 代码审查的评论严重度筛选正式开放。仓库有三档可选：默认发布全部评论，也可以只发中、高严重度评论，或只发高严重度评论。这里的严重度是 Copilot 给反馈标出的级别。选中高两档后，低严重度建议就不会发到拉取请求（PR）里。<a href="https://blog.github.com/changelog/2026-12-09-filter-comments-by-severity-in-copilot-code-review-ga">GitHub 更新公告</a></p>

<p lang="en">On December 9, GitHub made severity filters generally available for Copilot code review. Repositories can post all comments by default, post medium- and high-severity comments, or post only high-severity comments. The filter uses Copilot’s severity labels. Choose medium and high, and low-severity suggestions stay out of the pull request.</p>

<p lang="zh-CN">仓库管理员可以进入 Settings → Copilot → Code review 调整。这个设置适用于 github.com 上可使用 Copilot 代码审查的仓库，涵盖 Copilot Pro、Pro+、Max、Business 和 Enterprise。调档前可以抽查近期 PR：如果团队还想看到中严重度的反馈，就选中高两档。如果低严重度里也有团队会采纳的建议，就保留默认的全部评论。</p>

<p lang="en">A repository admin can change the filter under Settings → Copilot → Code review. The setting is available on github.com for repositories with access to Copilot code review, including through Copilot Pro, Pro+, Max, Business, and Enterprise. Skim a few recent pull requests before picking a threshold. Choose medium and high if the team still acts on medium-severity feedback, or keep the default if it also finds value in low-severity suggestions. <a href="https://blog.github.com/changelog/2026-12-09-filter-comments-by-severity-in-copilot-code-review-ga">GitHub changelog</a></p>
