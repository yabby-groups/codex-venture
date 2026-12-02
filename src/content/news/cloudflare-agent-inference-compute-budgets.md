---
category: "coding"
summaryEn: "Check which model calls go through AI Gateway and which work runs on Workers or Durable Objects. Cloudflare provides a separate budget control for each layer."
summaryZh: "上线前沿请求路径查两处预算。AI Gateway 管经网关转发的推理请求，Workers 和 Durable Objects 的支出在账单设置里按产品管理。"
tags: ["cloudflare", "ai-gateway", "workers", "durable-objects", "billing"]
titleEn: "Where to set inference and compute budgets for a Cloudflare agent"
titleZh: "Cloudflare 上的 Agent，推理和后台计算分别去哪设预算"
blocks: [{"columns": [{"en": "Where usage occurs", "zh": "费用发生在哪里"}, {"en": "Where to check the budget", "zh": "到哪里查预算"}], "kind": "facts", "rows": [[{"en": "Inference routed through AI Gateway", "zh": "经 AI Gateway 转发的推理请求"}, {"en": "AI Gateway’s per-user or per-model budget", "zh": "AI Gateway 的按用户或按模型预算"}], [{"en": "Application work on Workers or Durable Objects", "zh": "在 Workers 或 Durable Objects 上运行的应用任务"}, {"en": "Billing → Spend limits for each product", "zh": "在 Billing → Spend limits 中按产品设置"}], [{"en": "Inference sent directly to a model provider", "zh": "直接发给模型供应商的推理请求"}, {"en": "Check the provider’s own spending controls", "zh": "查供应商自己的支出控制"}]], "title": {"en": "Budget checks by request path", "zh": "沿调用路径查预算"}}]
type: "workflows"
version: "Cloudflare Spend Management Beta for PayGo Workers and Durable Objects, announced 2026-11-13"
verified: "2026-12-02"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-02T08:05:03+08:00"
sources: [{"title": "Introducing Spend Management: Spending limits and alerts for Cloudflare", "url": "https://blog.cloudflare.com/spend-management"}]
---
<p lang="zh-CN">给托管在 Cloudflare 上的 Agent 设预算，先顺着一次请求看它在哪儿花钱。比如，Worker 接到任务后通过 AI Gateway 调模型，再把进度写进 Durable Object。这条路径上，推理请求可以用网关预算管理，运行任务和保存状态涉及的两项产品则要分别检查支出设置。</p>

<p lang="en">Before setting a budget for an agent hosted on Cloudflare, trace where a request incurs charges. A Worker might receive the job, call a model through AI Gateway, and write progress to a Durable Object. The inference request falls under the gateway’s budget controls. Check the spending settings for each product that runs the job or stores its state.</p>

<p lang="zh-CN">Cloudflare 11 月 13 日的公告把 Spend Management Beta 开放给按量付费客户，首批支持 Workers 和 Durable Objects。进控制台的 Manage Account → Billing → Spend limits，启用实际用到的产品，设置支出限额，并按需填写通知邮箱和预警阈值。公告还说明，可以选择在触及限额时暂停活动。上线前也查一下应用的备用模型路径，确认它是否同样经过网关。对于在途任务和排队重试，公告摘录没有说明触顶后的行为。若业务依赖任务在触顶时停止，需另行验证。<a href="https://blog.cloudflare.com/spend-management">Cloudflare 官方公告</a></p>

<p lang="en">Cloudflare’s November 13 announcement opened the Spend Management beta to pay-as-you-go customers, starting with Workers and Durable Objects. In the dashboard, go to Manage Account → Billing → Spend limits, enable the products you use, and set a limit. You can add an email recipient and alert thresholds, and choose to pause activity when the limit is reached. Before launch, check whether any fallback model calls go through the gateway too. The announcement excerpt leaves open what happens to in-flight jobs and queued retries. Verify that behavior separately if your application depends on those jobs stopping at the cap. <a href="https://blog.cloudflare.com/spend-management">Cloudflare’s announcement</a></p>
