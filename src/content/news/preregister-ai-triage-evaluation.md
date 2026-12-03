---
category: "coding"
summaryEn: "A word list tied a local model in Ken W Alger’s first pass at comment triage. Set the baseline, review cutoff, sampling rules, and labeling order before testing your own queue."
summaryZh: "Ken W Alger 的评论分流初测里，一张词表就打平了本地模型。评测自己的队列前，先约定基线、每天能看多少条、何时停止收样，以及何时揭晓预测。"
tags: ["evaluation", "triage", "preregistration"]
titleEn: "Before you test AI triage, decide how many items you’ll actually read"
titleZh: "测试 AI 分流前，先定下你每天会看队列前几条"
blocks: [{"items": [{"en": "Record the frozen word list, model and prompt, ranking rules, review capacity K, and tie-breaking rule.", "zh": "记下冻结的词表、模型与提示词、排序规则、可审阅的前 K 条和并列时的排序规则。"}, {"en": "Define an important item, the source of incoming items, the sampling cutoff, and how to handle duplicates and ambiguous cases.", "zh": "定义什么算重要项目、从哪里收样、何时停止，以及如何处理重复和难以判断的项目。"}, {"en": "Set how much the model must improve the share of important items in the first K slots to justify moving beyond the word list.", "zh": "提前定好前 K 条覆盖的重要项目比例要提高多少，才值得从词表换成模型。"}], "kind": "steps", "title": {"en": "What to write down before collecting samples", "zh": "收样前写进方案的三项内容"}}]
type: "workflows"
version: "Based on Ken W Alger’s December 1, 2026 account. Workflow applies to ranked triage queues."
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-12-03T08:00:35+08:00"
sources: [{"title": "Sealing My Own Experiment", "url": "https://dev.to/kenwalger/sealing-my-own-experiment-1674"}]
---
<p lang="zh-CN">Ken W Alger 用本地模型给博客评论分流，第一轮被一张词表打平。按原来的分流规则，即使分类全对，仍有超过四成重要评论留在队列中段。他用同一批旧评论开发和打分，标注时也已经读过其中大部分。Alger 在 12 月 1 日的续篇里写道，他在 11 月 2 日封存了下一轮方案。<a href="https://dev.to/kenwalger/sealing-my-own-experiment-1674">Alger 的实验记录</a></p>

<p lang="en">A word list tied Ken W Alger’s local model in his first pass at triaging blog comments. Under the original routing rules, even perfect classification would have left more than four in ten important comments in the middle of the queue. He had used the same old comments to build and score the system and already read most of them before labeling. In his December 1 follow-up, Alger wrote that he sealed the next test plan on November 2. <a href="https://dev.to/kenwalger/sealing-my-own-experiment-1674">Alger’s experiment write-up</a></p>

<p lang="zh-CN">测试自己的评论、邮件或工单分流时，先用实际审阅量确定队列切点。如果你每天只能看前 20 条，就比较词表和模型各自把多少重要项目排进前 20 条，再分别除以当天标为重要的项目总数。评测跨多天时，提前约定按天汇总的办法和没有重要项目的日子怎么处理。这个指标直接对应你每天能看到多少重要项目。</p>

<p lang="en">For your own comment, email, or ticket queue, set the cutoff to match how much you can review. If you read the first 20 items each day, count the important items each system puts in those 20 slots and divide by the day’s total number of important items. For a multi-day test, decide in advance how to combine daily scores and handle days with zero important items. The metric tracks how much important work reaches the part of the queue you actually read.</p>

<p lang="zh-CN">用带时间戳的记录保存方案，再按预定条件收集新样本。标注时隐藏词表和模型的预测、排序和得分。保存标签后，再揭晓两边的结果并按封存规则计分。下一轮若改词表、提示词或胜出门槛，就用一批新的样本验证改动。</p>

<p lang="en">Save a timestamped copy of the plan, then collect fresh samples under the rules you set. Hide both systems’ predictions, rankings, and scores while labeling. Save the labels before revealing the results and scoring against the frozen plan. If you change the word list, prompt, or bar for improvement in the next round, evaluate the revision on a fresh batch.</p>
