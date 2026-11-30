---
category: "agents"
summaryEn: "The open-source proxy uses Vercel Sandbox’s firewall forwarding to keep API credentials at the outbound proxy. Requests are denied if the policy evaluator is unavailable."
summaryZh: "exgress 接入 Vercel Sandbox 的防火墙转发，将 API 凭据留在出口代理。策略评估服务不可用时，请求会被拒绝。"
tags: ["vercel-sandbox", "egress", "api-credentials"]
titleEn: "exgress keeps API credentials at the edge of Vercel Sandbox"
titleZh: "exgress 在 Vercel Sandbox 出口注入 API 凭据"
editorial: {"score": 64, "tier": "standard", "audience": "adjacent"}
published: "2026-11-30T09:30:39+08:00"
sources: [{"title": "exgress/exgress", "url": "https://github.com/exgress/exgress"}]
---
<p lang="zh-CN">exgress 让 Vercel Sandbox 里的 Agent 可以经出口代理调用外部 API，由代理按策略放行并注入凭据。项目 README 把 Vercel Sandbox 防火墙的 forwardURL 转发列为首个接入点。对部署团队来说，凭据可以放在代理侧，Agent 发出的请求则由出口判断是否放行。<a href="https://github.com/exgress/exgress">项目 README</a></p>

<p lang="en">With exgress, an agent in Vercel Sandbox can call an external API through an outbound proxy that enforces policy and injects credentials. The project README lists the Vercel Sandbox firewall’s forwardURL forwarding as its first integration. Deployment teams can keep credentials at the proxy and have it decide which requests to allow. <a href="https://github.com/exgress/exgress">Project README</a></p>

<p lang="zh-CN">按文档描述，身份验证失败或策略评估服务不可用时，代理会拒绝请求，并留下写明原因的回执。依赖外部 API 的任务因此也要考虑评估服务中断的影响。exgress 的数据平面采用 Apache 2.0 许可，评估接口的协议公开，Principia 的语义评估器是商业产品。</p>

<p lang="en">According to the documentation, the proxy denies requests and records the reason when identity verification fails or the policy evaluator is unavailable. Teams running tasks that depend on external APIs will need to account for evaluator outages. The exgress data plane uses the Apache 2.0 license, the evaluator hook protocol is open, and Principia’s semantic evaluator is a commercial product.</p>
