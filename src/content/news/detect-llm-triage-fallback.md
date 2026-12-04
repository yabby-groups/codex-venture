---
category: "coding"
summaryEn: "An incident report describes a queue that kept moving for a week on fallback decisions. Use a simulated 429 to check whether your on-call team can see the same failure."
summaryZh: "一次事故中，告警队列靠兜底策略运行了一周。用模拟 429 检查自己的分流系统，看看队列照常推进时，值班人员能否收到模型降级告警。"
tags: ["llm-triage", "observability", "fallbacks"]
titleEn: "How to catch an LLM triage outage while the queue keeps moving"
titleZh: "告警队列还在走，怎么发现 LLM 已经停止分流"
type: "workflows"
version: "2026-12-03 incident write-up and proposed fallback drill"
verified: "2026-12-04"
status: "current"
tested: false
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-12-04T12:00:31+08:00"
sources: [{"title": "The Ledger Conservation Law: Why Unrecorded State Always Collects Its Tax", "url": "https://dev.to/huv0310/the-ledger-conservation-law-why-unrecorded-state-always-collects-its-tax-3o57"}]
---
<p lang="zh-CN">告警照常流转，负责分流的模型却停工了七天。怼怼胡在 2026 年 12 月 3 日的复盘中写道，审计发现那一周的每条告警都走了同一个兜底分支：全部保留，无一升级。故障始于上游模型返回的配额错误 HTTP 429。请求层捕获错误后改走兜底，队列得以继续处理事件。<a href="https://dev.to/huv0310/the-ledger-conservation-law-why-unrecorded-state-always-collects-its-tax-3o57">事故复盘</a></p>

<p lang="en">Alerts kept moving for seven days while the model responsible for triage was offline. In a December 3, 2026 incident write-up, 怼怼胡 reported that an audit found every alert that week took the same fallback path, retaining all alerts and escalating none. The upstream model had returned an HTTP 429 quota error. The request layer caught it and used the fallback, so the queue kept processing events. <a href="https://dev.to/huv0310/the-ledger-conservation-law-why-unrecorded-state-always-collects-its-tax-3o57">Incident write-up</a></p>

<p lang="zh-CN">给每条分流结果记录来源，分别统计模型判定和兜底结果。漏斗里即使只有一个「已处理」计数，也可以在它旁边展示兜底次数。对每条进入分流的事件，在模型调用最终失败时把连续失败计数加一，收到有效判定时清零。按值班响应要求设定阈值，达到阈值时发出一条能看到上游状态码的降级告警。让这条告警直接送达值班渠道，绕开正在降级的模型。</p>

<p lang="en">Record where each triage result came from and count model decisions and fallback results separately. Put the fallback count next to the overall processed count. For each event entering triage, increment a consecutive-failure counter if the model call ultimately fails, and reset it when a valid decision comes back. Set the threshold around how quickly the on-call team needs to respond. When it trips, send a degradation alert with the upstream status code directly to the on-call channel, bypassing model triage.</p>

<p lang="zh-CN">在测试环境替换上游响应，让它对足够多的测试事件持续返回 429，直到跨过阈值。检查队列是否按预定兜底策略继续推进、兜底计数是否随事件增加，以及值班渠道是否收到降级告警。再恢复正常响应，确认下一条有效判定会清零连续失败计数。这是根据复盘设计的演练，具体通过条件由团队的分流策略和响应时限决定。</p>

<p lang="en">In a test environment, stub the upstream response to return 429 for enough test events to cross the threshold. Check that the queue continues under the intended fallback policy, the fallback count rises with each event, and the on-call channel receives the degradation alert. Restore the normal response and verify that the next valid decision resets the failure streak. This drill is derived from the incident write-up. Set its pass criteria using your team’s triage policy and response window.</p>
