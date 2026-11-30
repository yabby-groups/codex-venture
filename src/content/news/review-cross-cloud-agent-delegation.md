---
category: "agents"
summaryEn: "A Google Cloud and Microsoft Foundry prototype uses distinct tokens along a single balance request. Turn that request into a design review of token audience and business authorization."
summaryZh: "一个 Google Cloud 与 Microsoft Foundry 的原型为同一笔余额查询逐跳使用不同令牌。用这笔请求核对令牌受众，以及账户 API 该独立校验的业务授权。"
tags: ["agent-identity", "delegation", "google-cloud", "microsoft-foundry"]
titleEn: "Two agents and one balance request. What should the accounts API verify?"
titleZh: "两个跨云 Agent 代查余额，账户 API 要核验什么？"
blocks: [{"kind": "notice", "text": {"en": "Moreno describes a proof of concept with example identifiers. Use it to review the delegation chain. Verify the platform-specific exchange, supported claims, and API validation against implementation documentation before deploying.", "zh": "Moreno 描述的是使用示例标识符的概念验证。可用它评审委托链。部署前应按实施文档核实各平台的交换方式、支持的声明与 API 校验。"}, "title": {"en": "Scope of the example", "zh": "案例适用范围"}}]
type: "workflows"
version: "Google Agent Runtime and Microsoft Foundry proof of concept, November 2026"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "vertical"}
published: "2026-11-30T12:04:23+08:00"
sources: [{"title": "Who is the agent acting for? A customer's sign-in across Google Agent Platform and Microsoft Foundry, one token per hop", "url": "https://dev.to/gde/who-is-the-agent-acting-for-a-customers-sign-in-across-google-agent-platform-and-microsoft-56d2"}]
---
<p lang="zh-CN">客户登录后问余额，请求先到 Google Cloud Agent Runtime 上的 Agent B，再到 Microsoft Foundry 上的 Agent A，最后由 Agent A 调用账户 API。在 Miguel Moreno 为 Google Developer Experts 撰写的概念验证中，链路上的每个参与方收到不同的令牌。账户 API 的设计目标是核验三件事：客户是谁、哪些 Agent 在代办，以及本次调用是否在授权范围内。 <a href="https://dev.to/gde/who-is-the-agent-acting-for-a-customers-sign-in-across-google-agent-platform-and-microsoft-56d2">Moreno 的原文</a></p>

<p lang="en">A signed-in customer asks for a balance. The request reaches Agent B in Google Cloud Agent Runtime, then Agent A in Microsoft Foundry, which calls the accounts API. In the proof of concept Miguel Moreno wrote about for Google Developer Experts, each participant receives a different token. The accounts API is meant to verify the customer's identity, which agents are acting for them, and whether the call is within the delegated permissions. <a href="https://dev.to/gde/who-is-the-agent-acting-for-a-customers-sign-in-across-google-agent-platform-and-microsoft-56d2">Moreno's write-up</a></p>

<p lang="zh-CN">评审自己的设计时，先把一笔查余额请求画成三条箭头，从登录端到 Agent B，再到 Agent A，最后到账户 API。每条箭头旁写下四项信息：代表哪个客户、当前由谁发起、令牌签发给哪个接收方，以及接收方获准执行什么。到了最后一跳，单独标出账户 API 应自行核验的证据。请求参数中的账户编号可以指明要查的对象，API 还要核验该客户是否授权了这次代办操作。</p>

<p lang="en">To review your own design, draw one balance request as three arrows, from the sign-in surface to Agent B, then to Agent A, then to the accounts API. Annotate each arrow with the customer being represented, the party initiating the hop, the recipient the token is issued for, and the action that recipient is allowed to perform. On the final hop, mark the evidence the API must verify itself. An account number in the request identifies the record to look up. The API also needs to verify that the customer authorized the delegated action.</p>

<p lang="zh-CN">用两道问题结束评审。签发给 Agent A 的令牌如果被送到账户 API，API 会依据什么拒绝？如果最后一跳的令牌确实签发给账户 API，但请求参数指向另一位客户，API 在哪里拦下这次查询？前者检查令牌受众，后者检查业务层对客户与账户的授权约束。</p>

<p lang="en">Close the review with two questions. If a token issued for Agent A reaches the accounts API, what does the API check to reject it? If the last-hop token was issued for the accounts API but the request names another customer's account, where is the look-up denied? The first question checks the token audience. The second checks how the application enforces authorization for that customer and account.</p>
