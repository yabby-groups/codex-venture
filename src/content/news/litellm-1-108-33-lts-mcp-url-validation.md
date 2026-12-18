---
category: "agents"
summaryEn: "The LTS patch lists configuration changes for internal identity providers, redirects and HTTP proxies, with a consequential tradeoff for disabling URL validation."
summaryZh: "LTS 补丁列出内网身份提供商、重定向和 HTTP 代理场景的配置要求；关闭 URL 校验也会关闭全部出站地址检查。"
tags: ["litellm", "mcp", "lts"]
titleEn: "LiteLLM LTS patch calls for MCP URL configuration changes"
titleZh: "LiteLLM LTS 补丁要求部分 MCP 部署调整地址配置"
editorial: {"score": 62, "tier": "standard", "audience": "vertical"}
published: "2026-12-18T12:01:01+08:00"
sources: [{"title": "1.108.33 (LTS)", "url": "https://github.com/BerriAI/litellm/releases/tag/v1.108.33"}]
---
<p lang="zh-CN">LiteLLM 1.108.33 LTS 的发布说明要求部分 MCP 网关部署调整出站地址配置：如果 OAuth 登录使用内网身份提供商，需要把其主机加入 <code>user_url_allowed_hosts</code>；如果令牌或注册地址会重定向，则应将 <code>token_url</code> 或 <code>registration_url</code> 设为最终地址。</p>

<p lang="en">LiteLLM 1.108.33 LTS calls for outbound URL configuration changes in some MCP gateway deployments. If OAuth sign-in uses an internal identity provider, its host needs to be added to <code>user_url_allowed_hosts</code>. If a token or registration URL redirects, <code>token_url</code> or <code>registration_url</code> should point to the final URL.</p>

<p lang="zh-CN">对于调用内网或重定向 API 的 OpenAPI 型 MCP 工具，发布说明要求设置基础 URL 或将主机加入允许列表。如果网关只能通过 HTTP 代理访问互联网，发布说明给出的设置是 <code>litellm_settings.user_url_validation: false</code>。但这个选项会关闭所有出站 URL 检查；升级时应把这一代价纳入决定。</p>

<p lang="en">For OpenAPI-based MCP tools that call an internal or redirecting API, the release notes call for setting the base URL or allowing the host. If the gateway reaches the internet only through an HTTP proxy, the documented setting is <code>litellm_settings.user_url_validation: false</code>. That option disables all outbound URL checks, a tradeoff administrators should consider when upgrading.</p>
