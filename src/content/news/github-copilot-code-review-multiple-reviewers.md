---
category: "coding"
summaryEn: "GitHub is combining findings from independent reviewers in Copilot code review. Teams weighing an extra pass can use past pull requests to measure how many additional, actionable bugs it catches at the same budget."
summaryZh: "Copilot 代码审查开始汇总多个独立审查器的发现。想判断多跑一轮是否划算，可以用历史 PR 比较同样预算下多找出了多少值得修复的问题。"
tags: ["github-copilot", "code-review", "pull-requests"]
titleEn: "GitHub rebuilds Copilot code review’s Lite and Balanced tiers and adds Max"
titleZh: "GitHub 用多个审查器重做 Copilot 审查两档，并推出 Max"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-02T16:01:01+08:00"
sources: [{"title": "More agents, fewer blind spots: Inside GitHub Copilot code review", "url": "https://blog.github.com/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review"}]
---
<p lang="zh-CN">GitHub 在 2026 年 11 月 30 日的工程文章中披露，Copilot 代码审查已用多个独立审查器重做 Lite 和 Balanced 档，并为风险较高的拉取请求推出 Max 档。审查器采用互补模型，各自检查同一个 PR，系统再把发现合成一份审查结果。<a href="https://blog.github.com/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review">GitHub 工程文章</a></p>

<p lang="en">In a November 30, 2026 engineering post, GitHub said it had rebuilt Copilot code review’s Lite and Balanced tiers around multiple independent reviewers and introduced a Max tier for higher-stakes pull requests. Reviewers using complementary models examine the same PR separately, and Copilot combines their findings into a single review. <a href="https://blog.github.com/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review">GitHub engineering post</a></p>

<p lang="zh-CN">作者 Alejandro Carderera de Diego 和 Timothée Defoin 根据 GitHub 自身经验报告，在价格相同的情况下，几个互补的小模型往往比一个更强的模型更有效。文章用一道概率题解释这个设计：假设每轮都有 60% 的概率发现同一个缺陷，而且每轮独立，两轮中至少有一轮发现它的概率就是 84%。实际收益取决于第二个审查器能补上多少第一轮的漏报。</p>

<p lang="en">Authors Alejandro Carderera de Diego and Timothée Defoin report that, in GitHub’s experience, several smaller reviewers with complementary models often outperform one stronger reviewer at the same price. Their illustration assumes each pass has a 60% chance of finding a particular bug and that the passes are independent. Under those assumptions, two passes have an 84% chance of catching it at least once. The practical gain depends on how often the second reviewer catches something the first missed.</p>

<p lang="zh-CN">如果团队正在考虑多跑一轮，可以拿同一批有已知缺陷和修复记录的历史 PR，对比单个强模型和多个小模型。先合并指向同一问题的评论，再核对有多少条发现确实需要修复。同时记录误报、合并前的重复评论数、每个 PR 的审查成本和等待时间。这样就能看出多跑一轮补了哪些漏报，以及这些发现花了多少预算。</p>

<p lang="en">If your team is considering an extra review pass, compare one stronger model with several smaller ones on the same set of historical PRs with documented bugs and fixes. Group comments that flag the same issue, then verify which distinct findings actually call for a fix. Track false positives, duplicates before grouping, cost per PR, and time to receive the review. That shows which misses the extra pass caught and what it cost to catch them.</p>
