---
category: "agents"
summaryEn: "A replay of one OpenHands configuration gained 10.3 percentage points in completion by allowing up to four attempts. The reported figures imply about $4.90 in extra spending per additional completion."
summaryZh: "一个 OpenHands 配置的基准回放把尝试上限从一次提到四次，完成率增加 10.3 个百分点。据论文数据推算，每多完成一项约多花 4.9 美元。"
tags: ["openhands", "agent-retries", "inference-cost"]
titleEn: "What extra completions cost when OpenHands gets up to four attempts"
titleZh: "OpenHands 最多尝试四次，多完成一项要花多少钱？"
editorial: {"score": 89, "tier": "featured", "audience": "core"}
published: "2026-11-29T23:45:47+08:00"
sources: [{"title": "The Retry Tax: Why Static Same-Task Retries Can Cost More per Completion", "url": "https://arxiv.org/abs/2611.29133"}]
---
<p lang="zh-CN">在一个 OpenHands 配置的基准回放中，把尝试上限从一次提高到四次，任务完成率从 59.7% 升至 70.0%，平均每个完成任务的成本从约 0.70 美元升至 1.32 美元。按预印本给出的四舍五入数据推算，两种上限之间，每多完成一项任务要多花约 4.9 美元。这个数字把两种策略的总支出差额除以新增完成数，体现的是整个上限调整的额外成本。</p>

<p lang="en">In a benchmark replay for one OpenHands configuration, raising the cap from one attempt to four increased estimated completion from 59.7% to 70.0% and average cost per completed task from about $0.70 to $1.32. Using the preprint's rounded figures, the higher cap cost about $4.90 per additional completion. That estimate divides the change in total spending by the extra completions across the two caps.</p>

<p lang="zh-CN">这项 11 月 24 日列入 arXiv 的研究重排了已有的基准运行记录，在验证成功或达到上限时停止。研究考察的策略每次都恢复原始提示词和工作区，下一次尝试不接收失败反馈。作者关于边际成本随轮次不下降的理论结论，依赖每项任务的成功率稳定、给定任务后各次尝试独立、单次尝试成本相同。给有自动验收的批任务设预算时，可以逐轮记录新增支出和新增通过数，再用相同的算法估算本轮每多通过一项花了多少钱。</p>

<p lang="en">The study, listed on arXiv on November 24, reordered existing benchmark runs and stopped each sequence at verified success or the attempt cap. The policy resets the original prompt and workspace and passes no failure feedback to the next attempt. The authors' result that marginal cost does not decrease across rounds assumes stable per-task success probabilities, independent attempts conditional on the task, and equal costs per attempt. For batch jobs with automated checks, logging incremental spending and newly passing tasks by round gives teams the same cost measure for their own runs.</p>
