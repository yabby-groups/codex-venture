---
category: "coding"
summaryEn: "Inbox labels moves, renames, and extractions so reviewers can find where code went before checking what changed. An optional model pass covers unlabeled changes and requires your own key."
summaryZh: "Inbox 给移动、重命名和提取加上标记，方便审查者先找到代码去了哪里。引擎未标注的改动可选用模型再看一遍，需要自带密钥。"
tags: ["code-review", "refactoring", "plannotator"]
titleEn: "When a refactor moves a function, Plannotator labels the move"
titleZh: "重构把函数挪了位置，Plannotator 在 diff 里标出移动"
type: "insights"
version: "Inbox product page, verified 2026-12-07"
verified: "2026-12-07"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-07T16:04:41+08:00"
sources: [{"title": "Show HN: A dedicated inbox for code review", "url": "https://plannotator.ai/inbox/review"}]
---
<p lang="zh-CN">一次重构把整段函数挪走，逐行差异里就可能出现一大片删除和新增。Plannotator 的 Inbox 产品页展示了另一种读法。它把识别出的代码移动、重命名、函数提取和格式调整单独标出来。审查大型重构时，可以先沿着移动标记找到代码的新位置，再对照源码和测试看行为有没有变化。</p>

<p lang="en">Move a whole function in a refactor and a line-by-line diff can show a wall of deletions and additions. Plannotator’s Inbox page shows a different way to read that change. It labels moves, renames, extractions, and reformatting when it recognizes them. On a large refactor, a move label gives you a place to start tracing the code before checking the source and tests for behavior changes.</p>

<p lang="zh-CN">Inbox 会把 GitHub、GitLab 的拉取请求和本地 Agent 改动汇总到同一列表。产品页还列出可选的模型复判，供引擎未标注的改动使用，需要自带密钥。本文依据产品页，未实测标注准确率。<a href="https://plannotator.ai/inbox/review">Inbox 产品页</a></p>

<p lang="en">Inbox brings GitHub and GitLab pull requests and local agent changes into one list. The product page also describes an optional second pass by a model for changes the engine couldn’t label. That pass requires your own key. This write-up draws on the product page and does not measure labeling accuracy. <a href="https://plannotator.ai/inbox/review">Inbox product page</a></p>
