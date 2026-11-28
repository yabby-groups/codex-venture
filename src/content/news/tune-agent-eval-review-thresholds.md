---
category: "coding"
summaryEn: "Replay several cutoffs on the same labeled traces to see how many failed bookings or missed handoffs each cutoff catches and how much work it sends to reviewers."
summaryZh: "用同一批人工标注记录试几个阈值，算清每档能抓住多少预约失败或漏转人工的对话，以及复核队列会有多长。"
tags: ["evals", "decision-models", "agents", "human-review"]
titleEn: "How to choose an agent review cutoff when human review is limited"
titleZh: "人工复核名额有限，怎么选 Agent 评测的送审阈值？"
blocks: [{"kind": "notice", "text": {"en": "Suppose a batch contains 100 traces. At 0.50, 12 go to review and 5 labeled failures are missed. At 0.35, 24 go to review and 2 labeled failures are missed. The lower cutoff catches 3 more failures and creates 12 more reviews. A team that can review 20 traces per batch would need to try a cutoff between those two or revisit its review capacity.", "zh": "假设一批有 100 条记录。阈值为 0.50 时，送审 12 条，漏掉 5 条已标注的异常。降到 0.35 后，送审 24 条，漏掉 2 条。多抓到 3 条异常，也多了 12 条复核任务。如果每批只能复核 20 条，就得试试两者之间的阈值，或重新评估复核容量。"}, "title": {"en": "Worked example with hypothetical counts", "zh": "用假设数字算一笔账"}}]
type: "tutorials"
version: "2026-10-20 decision-model evaluation workflow"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-11-29T02:00:01+08:00"
sources: [{"title": "How To Use Decision Models for Evals", "url": "https://hamel.dev/blog/posts/decision-model-evals"}]
---
<p lang="zh-CN">预约失败或该转人工却没转的对话，如果模型给出的异常分数低于 0.50，就会被这道筛选漏掉。把达到阈值的记录送人工复核时，调低阈值可能找回这些异常，也会让更多记录进入队列。只要给一批运行记录做人工标注，就能算出每档阈值会漏掉多少异常、需要复核多少条。</p>

<p lang="en">A failed booking or a missed handoff slips through a 0.50 cutoff if the model scores it below that mark. When every trace at or above the cutoff goes to a human reviewer, lowering it can catch more failures and send more traces to the queue. Label a batch of production traces and you can count both the failures missed and the reviews required at each cutoff.</p>

<p lang="zh-CN">Hamel Husain 和 Antaripa Saha 在 2026 年 10 月 20 日发表的文章中，用 100 条公寓租赁 Agent 的对话与动作记录评估了多款决策模型。预约失败和漏转人工都是他们要识别的异常。下面的流程沿用这个问题设定，具体阈值由你自己的记录决定。<a href="https://hamel.dev/blog/posts/decision-model-evals">原文</a></p>

<p lang="en">In their October 20, 2026 article, Hamel Husain and Antaripa Saha evaluated several decision models on 100 conversation and action traces from an apartment leasing agent. Failed bookings and missed handoffs were among the failures they looked for. The workflow below uses the same setup, with the cutoff determined by your own traces. <a href="https://hamel.dev/blog/posts/decision-model-evals">Original article</a></p>

<p lang="zh-CN">先写清楚什么算预约失败、什么情况下必须转人工，再按同一规则标注记录。留出一组记录做最后检查，其余用来选阈值。对同一批调参记录只打一次分，然后在表格里逐档填写阈值、送审总数、漏报数，以及漏报里有多少条是漏转人工。送审总数统计所有分数达到阈值的记录，漏报数只统计低于阈值且被人工标为异常的记录。要估算每天的队列量，尽量让调参样本反映日常流量中的异常比例。</p>

<p lang="en">Define what counts as a failed booking and when a handoff is required, then label traces using those rules. Set aside a batch for the final check and use the rest to choose a cutoff. Score the tuning traces once, then make a spreadsheet with one row per cutoff. Record the total sent to review, the number of missed failures, and how many of those misses were handoff failures. The review total includes every trace at or above the cutoff. Misses are traces below it that a human labeled as failures. To estimate daily queue size, use a tuning sample that reflects how often failures occur in normal traffic.</p>

<p lang="zh-CN">先筛出人工能处理的档位，再按漏报代价选一个阈值。如果漏转人工的后果更重，就单看这一栏。固定阈值后，在留出的记录上重算同一组数字，检查队列量和漏报是否都能接受。如果打算把分数当成概率使用，可以另做校准检查。把相近分数的记录放在一组，对照每组的分数和人工标注的实际异常比例。</p>

<p lang="en">Start with cutoffs your reviewers can handle, then choose among them based on the cost of missed failures. If missed handoffs carry a higher cost, look at that column on its own. Fix the cutoff and recompute the same counts on the held-out traces to check whether both workload and misses are acceptable. If you plan to use scores as probabilities, check calibration separately. Group traces with similar scores and compare those scores with the observed share of human-labeled failures in each group.</p>
