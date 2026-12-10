---
category: "open-source"
summaryEn: "LiteLLM v1.113.1 fixes cost tracking for `/v1/messages` retries and fallbacks. Teams using gateway records for chargebacks can focus their review on requests handled during v1.113.0."
summaryZh: "LiteLLM v1.113.1 修正了 `/v1/messages` 重试和回退时的费用计算。用网关记录做成本分摊的团队可优先核对 v1.113.0 期间走过这两条路径的请求。"
tags: ["litellm", "ai-gateway", "cost-tracking"]
titleEn: "LiteLLM fixes wrong deployment pricing on message retries and fallbacks"
titleZh: "LiteLLM 修复消息重试和回退时用错部署单价的问题"
editorial: {"score": 63, "tier": "standard", "audience": "vertical"}
published: "2026-12-10T10:00:13+08:00"
sources: [{"title": "v1.113.1", "url": "https://github.com/BerriAI/litellm/releases/tag/v1.113.1"}]
---
<p lang="zh-CN">一次 <code>/v1/messages</code> 请求重试成功，或在切换到备用部署后成功，LiteLLM 仍可能按另一个部署的单价计费。BerriAI 在 12 月 9 日发布的 v1.113.1 中修复了这项成本追踪错误（#57490）。发布说明将问题追溯到 v1.113.0。</p>

<p lang="en">A <code>/v1/messages</code> request could succeed on retry or after switching to a fallback deployment and still be priced by LiteLLM using a different deployment’s rate. BerriAI fixed the cost-tracking bug in its December 9 release, v1.113.1, under #57490. The release notes trace the regression to v1.113.0.</p>

<p lang="zh-CN">如果你用自托管网关的费用记录做团队预算或内部成本分摊，先筛出运行 v1.113.0 期间发生过重试或回退的 <code>/v1/messages</code> 请求。能确认实际处理请求的部署时，用该部署的单价核对 LiteLLM 的费用记录，再判断是否需要调整已分摊的成本。</p>

<p lang="en">If you use your self-hosted gateway’s cost records for team budgets or internal chargebacks, start with <code>/v1/messages</code> requests that retried or fell back while the gateway was running v1.113.0. Where you can identify the deployment that served the request, check LiteLLM’s recorded cost against that deployment’s rate before deciding whether to adjust the allocation.</p>
