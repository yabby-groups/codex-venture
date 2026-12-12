---
category: "open-source"
summaryEn: "LiteLLM v1.113.3 documents a setting that can leave team or API-key spend totals incomplete after an upgrade."
summaryZh: "LiteLLM v1.113.3 的发布说明指出，升级后核对团队或 API 密钥的花费时，要把台账开关和待入账记录一起算进去。"
tags: ["litellm", "spend-tracking", "ai-gateway"]
titleEn: "Queued LiteLLM spending waits for the ledger to reopen"
titleZh: "LiteLLM 关闭费用台账后，已排队的花费要等重开才入账"
editorial: {"score": 64, "tier": "standard", "audience": "vertical"}
published: "2026-12-12T14:00:15+08:00"
sources: [{"title": "v1.113.3", "url": "https://github.com/BerriAI/litellm/releases/tag/v1.113.3"}]
---
<p lang="zh-CN">LiteLLM 网关里已经排队的花费记录，也会受费用台账开关影响。12 月 12 日发布的 v1.113.3 说明指出，当 <code>use_spend_logs_ledger</code> 设为 <code>false</code> 时，台账队列里已有的记录会等到台账重新启用后才继续计入花费汇总。</p>

<p lang="en">Turning off LiteLLM’s spend ledger also affects records that are already queued. The v1.113.3 release notes, published December 12, say that when <code>use_spend_logs_ledger</code> is set to <code>false</code>, records already in the ledger queue wait until the ledger is enabled again before they can be applied to spend totals.</p>

<p lang="zh-CN">如果升级后发现某个团队或 API 密钥的花费低于预期，核对报表时把台账开关和关闭前的积压一起查。只要还有记录在队列里等待入账，网关上的汇总就可能低于最终入账金额。</p>

<p lang="en">If a team or API key shows lower spend than expected after an upgrade, check both the ledger setting and any backlog from before it was switched off. While records are still waiting in the queue, the gateway’s total can be lower than the amount that will eventually be recorded.</p>
