---
category: "open-source"
summaryEn: "BloodGateway's documented design gives each person or application a revocable key with its own budget and model restrictions."
summaryZh: "BloodGateway 的文档介绍了一种共享 API 的方式：给每个人或应用分配可撤销的密钥，并设置预算和模型限制。"
tags: ["ai-gateway", "self-hosted", "api"]
titleEn: "Give each AI API user a separate key and budget"
titleZh: "共用 AI API 时，给每个人单独的密钥和预算"
type: "open-source"
version: "README, verified 2027-01-01"
verified: "2027-01-02"
status: "current"
tested: false
project: "053139edd4fee924367b5d6a58f01c11aa98b0ef9a67cbcbcd27271b7760b5d1"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2027-01-02T04:00:59+08:00"
sources: [{"title": "bharathvaj-ganesan/blood-gateway", "url": "https://github.com/bharathvaj-ganesan/blood-gateway"}]
---
<p lang="zh-CN">与家人或多个应用共用 AI API 时，<a href="https://github.com/bharathvaj-ganesan/blood-gateway">BloodGateway</a> 作者 Bharathvaj Ganesan 给出的做法是为每个人或工具分配独立的网关密钥。根据项目 README，管理者可以设置月预算、限制密钥可用的模型，并单独撤销密钥；供应商密钥集中保存在网关一处。</p>

<p lang="en">For sharing AI APIs with family or across applications, <a href="https://github.com/bharathvaj-ganesan/blood-gateway">BloodGateway</a> author Bharathvaj Ganesan proposes giving each person or tool a separate gateway key. According to the README, an administrator can set a monthly budget, restrict which models a key may use and revoke it individually, while keeping provider keys together in the gateway.</p>

<p lang="zh-CN">项目列出 OpenAI、Anthropic、Gemini、OpenRouter 和兼容 OpenAI 的接口，并提供适用于 Linux x64 或 64 位 ARM 的 Docker 部署方式。现有文档摘录没有说明预算触顶后的具体行为或管理面板的安全边界；本文依据项目文档，本站尚未部署验证。</p>

<p lang="en">The project lists OpenAI, Anthropic, Gemini, OpenRouter and OpenAI-compatible APIs, and offers Docker deployment on Linux x64 or 64-bit ARM. The available documentation excerpts do not specify what happens when a budget is exhausted or define the management panel's security boundaries. This account is based on project documentation; we have not deployed it.</p>
