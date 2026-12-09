---
category: "agents"
summaryEn: "Microsoft demonstrated how to host OpenCode and Pi in isolated sessions and authenticate model calls with Entra. A pilot still needs a container, a small adapter, and a role assignment."
summaryZh: "微软演示了如何把 OpenCode 和 Pi 放进隔离的托管会话，用 Entra 身份调用模型。试点仍需准备容器、适配器和角色授权。"
tags: ["microsoft-foundry", "opencode", "pi", "microsoft-entra"]
titleEn: "OpenCode and Pi can call Foundry models without a gateway"
titleZh: "托管在 Foundry 的 OpenCode 和 Pi 可以绕过网关直连模型"
editorial: {"score": 68, "tier": "standard", "audience": "vertical"}
published: "2026-12-09T22:00:55+08:00"
sources: [{"title": "Foundry hosted agents: run coding harnesses like OpenCode and Pi", "url": "https://devblogs.microsoft.com/foundry/coding-harnesses-hosted-agents"}]
---
<p lang="zh-CN">OpenCode 和 Pi 可以在 Microsoft Foundry 的托管会话里直接调用 Foundry 模型。微软首席产品经理 Muzz Imam 在 2026 年 12 月 8 日发布的文章中演示了这套接法。两个 CLI 都能把 Entra 访问令牌作为 Bearer 凭据发给兼容 OpenAI API 的 Foundry 端点，省去模型网关和团队共享的 API 密钥。按微软的说明，每个会话都有独立沙箱，并保留自己的主目录。</p>

<p lang="en">OpenCode and Pi can call Foundry models directly from a Microsoft Foundry hosted session. Microsoft principal product manager Muzz Imam demonstrated the setup in a December 8, 2026 post. Both CLIs can send an Entra access token as a bearer credential to Foundry’s OpenAI-compatible endpoint, removing the need for a model gateway or a shared API key. Microsoft says each session gets its own sandbox and retains its own home directory.</p>

<p lang="zh-CN">试点需要准备装有 CLI 的容器，以及一个通过 Responses 接口运行单次非交互式 CLI 回合的适配器。适配器在每轮开始前获取令牌并交给 CLI，平台团队则要在 Foundry 资源上给托管 Agent 的 Entra 身份授予 Cognitive Services OpenAI User 角色。如果要换用别的 CLI，先确认它能否同时配置兼容端点和 Bearer 认证。微软这次演示用的是 <a href="https://devblogs.microsoft.com/foundry/coding-harnesses-hosted-agents">OpenCode 和 Pi</a>。</p>

<p lang="en">A pilot needs a container with the CLI installed and an adapter that runs one non-interactive CLI turn through a Responses endpoint. The adapter fetches a token before each turn and passes it to the CLI. The platform team grants the hosted agent’s Entra identity the Cognitive Services OpenAI User role on the Foundry resource. For another CLI, first check whether it supports both a configurable endpoint and bearer authentication. Microsoft’s demonstration covers <a href="https://devblogs.microsoft.com/foundry/coding-harnesses-hosted-agents">OpenCode and Pi</a>.</p>
