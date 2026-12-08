---
category: "agents"
summaryEn: "Microsoft’s public preview moves hosted-agent compute onto an AKS cluster your team operates. Foundry still routes calls, while your team handles cluster outages and sizes the node pool for concurrent sessions."
summaryZh: "微软公开预览允许托管 Agent 在团队自己的 AKS 上运行。Foundry 继续路由调用，集群故障由团队排查，并发会话能开多少也取决于团队准备的节点池容量。"
tags: ["microsoft-foundry", "aks", "hosted-agents", "public-preview"]
titleEn: "Foundry agents can run on your AKS cluster. Who handles outages and capacity?"
titleZh: "Foundry Agent 跑在自己的 AKS 上，故障和并发由谁管？"
blocks: [{"kind": "notice", "text": {"en": "The announcement lists AKS Standard on Kubernetes 1.31 or later, Azure CNI Overlay or Pod Subnet, network policy, an OIDC issuer, and workload identity among the prerequisites.", "zh": "公告列出的前提包括运行 Kubernetes 1.31 或更高版本的 AKS Standard、Azure CNI Overlay 或 Pod Subnet、网络策略、OIDC 颁发者和工作负载标识。"}, "title": {"en": "Cluster prerequisites to check", "zh": "试点前先核对集群条件"}}]
editorial: {"score": 68, "tier": "standard", "audience": "vertical"}
published: "2026-12-08T08:11:35+08:00"
sources: [{"title": "Hosted agents on your own AKS cluster, in public preview", "url": "https://devblogs.microsoft.com/foundry/hosted-agents-on-your-own-aks-public-preview"}]
---
<p lang="zh-CN">微软 Foundry 首席产品经理 Muzz Imam 于 2026 年 12 月 7 日宣布，Foundry Agent Service 的托管 Agent 可以部署到团队自己运营的 Azure Kubernetes Service（AKS）集群，目前处于公开预览。Foundry 仍负责 Agent 编排和经身份验证的调用路由，沿用原有 API、azd 部署流程和端点。每个会话在专用 Agent 节点池中运行，各自使用一个由轻量虚拟机隔离的 Pod。<a href="https://devblogs.microsoft.com/foundry/hosted-agents-on-your-own-aks-public-preview">微软 Foundry 公告</a></p>

<p lang="en">On December 7, 2026, Microsoft Foundry principal product manager Muzz Imam announced a public preview that lets teams run hosted agents from Foundry Agent Service on their own Azure Kubernetes Service (AKS) clusters. Foundry still handles orchestration and authenticated request routing, with the same APIs, azd deployment flow, and endpoint. Each session runs in its own lightweight VM-isolated pod on a dedicated agent node pool. <a href="https://devblogs.microsoft.com/foundry/hosted-agents-on-your-own-aks-public-preview">Microsoft Foundry announcement</a></p>

<p lang="zh-CN">遇到集群、节点或网络故障，由运营 AKS 的团队排查。该团队还负责身份与权限、镜像和本方监控。Foundry 服务本身的健康状态，以及 Foundry 管理的集群组件的部署和更新，归微软负责。要评估试点能同时跑多少会话，得看专用节点池能提供多少容量。</p>

<p lang="en">The team operating AKS handles cluster, node, and network failures. It also owns identity and access configuration, agent images, and its own monitoring. Microsoft owns Foundry service health and the deployment and updates of Foundry-managed components on the cluster. To estimate how many sessions a pilot can run at once, start with the capacity of the dedicated node pool.</p>

<p lang="zh-CN">预览版只接受容器镜像，试点团队需要先把 Agent 打包成镜像。如果业务流程依赖用内存快照恢复会话，这项能力在当前预览中尚不可用。</p>

<p lang="en">The preview accepts container images, so pilot teams need to package their agents before deploying. Workflows that depend on restoring a session from a memory snapshot will have to wait for that capability.</p>
