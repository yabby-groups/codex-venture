---
category: "open-source"
summaryEn: "The release notes spell out what to check for internal MCP hosts, OAuth redirects, and HTTP proxies—and the cost of disabling URL validation."
summaryZh: "新版发布说明列出 MCP 内网主机、OAuth 重定向和 HTTP 代理的配置要点，也说明关闭 URL 验证的代价。"
tags: ["litellm", "mcp", "oauth"]
titleEn: "LiteLLM 1.114.1 flags MCP connection settings for internal hosts and proxies"
titleZh: "LiteLLM 1.114.1 提醒检查 MCP 内网地址与代理配置"
editorial: {"score": 62, "tier": "standard", "audience": "vertical"}
published: "2026-12-18T16:00:05+08:00"
sources: [{"title": "v1.114.1", "url": "https://github.com/BerriAI/litellm/releases/tag/v1.114.1"}]
---
<p lang="zh-CN">LiteLLM v1.114.1 的发布说明提示，自托管网关连接 MCP 工具时，内网地址、重定向和 HTTP 代理可能需要调整配置。使用内网身份提供商进行 MCP OAuth 登录的部署，需要把其主机加入 <code>user_url_allowed_hosts</code>；如果 OAuth 令牌或注册地址会重定向，则应将 <code>token_url</code> 或 <code>registration_url</code> 设为最终地址。</p>

<p lang="en">LiteLLM v1.114.1 flags configuration changes for self-hosted gateways connecting to MCP tools through internal addresses, redirects, or HTTP proxies. Deployments using an internal identity provider for MCP OAuth sign-in need to add its host to <code>user_url_allowed_hosts</code>. If an OAuth token or registration URL redirects, set <code>token_url</code> or <code>registration_url</code> to the final URL.</p>

<p lang="zh-CN">对于调用内网或重定向 API 的 OpenAPI 型 MCP 工具，发布说明要求设置基础 URL 或将目标主机加入允许列表。如果网关只能通过 HTTP 代理访问互联网，说明建议设置 <code>litellm_settings.user_url_validation: false</code>。这个设置会恢复旧的 MCP 行为，但也会关闭所有出站 URL 检查；升级时应把这一代价纳入选择。</p>

<p lang="en">For OpenAPI-based MCP tools calling an internal or redirecting API, the release notes say to set the base URL or allowlist the host. If the gateway can reach the internet only through an HTTP proxy, they recommend setting <code>litellm_settings.user_url_validation: false</code>. That restores the previous MCP behavior but also disables all outbound URL checks, a tradeoff to consider during an upgrade.</p>
