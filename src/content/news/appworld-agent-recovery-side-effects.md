---
category: "agents"
summaryEn: "An AppWorld study found lasting errors after 30 of 143 partial executions with known outcomes. A repeated-call check caught only 41% of harmful recoveries."
summaryZh: "AppWorld 研究在 143 次结局可判定的部分执行中发现，30 次恢复留下了持续到运行结束的错误。查重复调用只捕捉到 41% 的有害恢复。"
tags: ["appworld", "agent-evaluation", "retries"]
titleEn: "An agent can finish the task and still leave the wrong order behind"
titleZh: "Agent 重试后做完了任务，订单却可能还是错的"
editorial: {"score": 89, "tier": "featured", "audience": "core"}
published: "2026-11-29T05:15:55+08:00"
sources: [{"title": "Agent Recovery Gone Wrong: Measuring Harm Beyond Duplicate Calls", "url": "https://arxiv.org/abs/2611.31554"}]
---
<p lang="zh-CN">一段下单代码报错时，前面的写入可能已经生效。Agent 改写代码后继续运行，最后可能多下一单，也可能第一次就买错商品。11 月 25 日公布的一篇 AppWorld 预印本从十个模型的运行记录中分层抽取了 200 个候选片段，并用数据库状态确认了 145 次部分执行。在结局可判定的 143 次中，作者发现 30 次恢复造成的错误一直留到运行结束，对这类事件的分层加权估计为 24.6%。</p>

<p lang="en">When a block of ordering code fails, an earlier write may already have taken effect. An agent that rewrites the block and carries on can place an extra order or buy the wrong item on its first successful write. In an AppWorld preprint announced November 25, the authors drew a stratified sample of 200 candidate episodes from runs across ten models and confirmed 145 partial executions against database state. Of the 143 with a determinable outcome, 30 had recovery errors that persisted to the end of the run, yielding a stratification-weighted estimate of 24.6% for this kind of episode.</p>

<p lang="zh-CN">作者的重复调用规则找到了 75% 的重复写入案例，但只捕捉到全部有害恢复的 41%。给下单、改 CRM 或批量更新的 Agent 做验收时，可以在检查任务是否完成之后，再核对哪些写入实际生效、改了哪个对象、各生效了几次。用例可以分别覆盖重复写入、误删和写错对象。论文的比例适用于所研究的 AppWorld 部分执行事件。</p>

<p lang="en">The authors’ repeated-call rule caught 75% of duplicate-effect cases and 41% of all harmful recoveries. When testing an agent that places orders, edits CRM records, or makes bulk updates, check whether it completed the task, then verify which writes took effect, which records they touched, and how many times each write took effect. Include cases for duplicate writes, accidental deletion, and writes to the wrong record. The reported rate applies to the AppWorld partial-execution episodes under study.</p>
