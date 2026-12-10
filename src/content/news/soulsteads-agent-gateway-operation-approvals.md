---
category: "agents"
summaryEn: "Soulsteads documents how to scope a short-lived agent key to approved vendor operations while leaving vendor credentials with the gateway and credential service."
summaryZh: "Soulsteads 的部署示例把权限划到外部服务的具体操作。Agent 使用短期网关密钥，供应商凭证留在网关和凭证服务。"
tags: ["agent-gateway", "network-policy", "approvals"]
titleEn: "Soulsteads lets an agent check a build while two humans approve production promotion"
titleZh: "Agent 可以查构建状态，推进生产要两人批准"
type: "open-source"
version: "Restricted deployment described in project documentation verified 2026-12-10"
verified: "2026-12-11"
status: "current"
tested: false
project: "d271a9240f3134d81871554f400838d19380a479622de3c333ee69d61b815124"
editorial: {"score": 73, "tier": "standard", "audience": "vertical"}
published: "2026-12-11T04:00:02+08:00"
sources: [{"title": "soulsteads/soulsteads-agent-gateway", "url": "https://github.com/soulsteads/soulsteads-agent-gateway"}]
---
<p lang="zh-CN">在 Soulsteads Agent Gateway 的文档示例里，发布 Agent 可以自动查询构建状态，但要把同一个外部服务里的构建推进到生产环境，得由两个人批准。团队可以把权限划到具体操作上，即使这些操作都由同一个供应商提供。</p>

<p lang="en">In the Soulsteads Agent Gateway documentation, a release agent can check build status automatically, but promoting a build to production in the same external service requires two approvers. Teams can set policy at the operation level, even when one vendor provides both operations.</p>

<p lang="zh-CN">按项目说明，Agent 持有的是只对获准操作有效的短期网关密钥，供应商凭证留在受信任的网关和凭证服务中。运营人员可以单独撤销某个 Agent 的网关密钥，无需轮换共用的供应商密钥。</p>

<p lang="en">According to the project, the agent gets a short-lived gateway key scoped to its permitted operations. Vendor credentials stay in the trusted gateway and credential service. An operator can revoke one agent’s gateway key without rotating the shared vendor key.</p>

<p lang="zh-CN">这套设计还依赖部署环境的网络规则。在文档描述的受限部署中，规则允许工作负载访问网关，阻断直接访问公网与公共 DNS，由网关向配置好的供应商发起 HTTPS 请求。本文依据项目文档，未验证实际部署。<a href="https://github.com/soulsteads/soulsteads-agent-gateway">项目与部署文档入口</a></p>

<p lang="en">The design also depends on deployment-level network rules. In the documented restricted setup, the workload can reach the gateway, while the rules block direct internet egress and public DNS. The gateway makes the HTTPS request to the configured vendor. This write-up draws on the project docs, with no deployment test. <a href="https://github.com/soulsteads/soulsteads-agent-gateway">Project and deployment documentation</a></p>
