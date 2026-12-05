---
category: "open-source"
summaryEn: "Check where your Gemini endpoint is configured before upgrading. LiteLLM v1.108.25 LTS rejects agent requests that still supply it in the request template."
summaryZh: "升级前检查 Gemini 端点设在哪里。LiteLLM v1.108.25 LTS 会拒绝仍在请求模板里指定端点的 Agent 请求。"
tags: ["litellm", "gemini", "vertex-ai"]
titleEn: "LiteLLM v1.108.25 LTS moves Gemini agent endpoints to proxy configuration"
titleZh: "LiteLLM v1.108.25 LTS 要求在代理端配置 Gemini Agent 端点"
editorial: {"score": 66, "tier": "standard", "audience": "vertical"}
published: "2026-12-05T12:00:21+08:00"
sources: [{"title": "1.108.25 (LTS)", "url": "https://github.com/BerriAI/litellm/releases/tag/v1.108.25"}]
---
<p lang="zh-CN">升级到 12 月 4 日发布的 LiteLLM v1.108.25 LTS 后，如果 <code>/v1beta/agents</code> 请求仍在 <code>litellm_params_template</code> 里用 <code>api_base</code> 指定 Gemini 端点，代理会返回 HTTP 400。发布说明要求把端点移到代理端，通过 <code>GEMINI_API_BASE</code> 配置。</p>

<p lang="en">After upgrading to LiteLLM v1.108.25 LTS, released December 4, requests to <code>/v1beta/agents</code> return HTTP 400 if they still set a Gemini endpoint via <code>api_base</code> in <code>litellm_params_template</code>. The release notes direct operators to configure the endpoint on the proxy with <code>GEMINI_API_BASE</code>.</p>

<p lang="zh-CN">维护 Vertex AI 或 Gemini 接入时，升级前可以先查调用方是否通过这条路由逐次传入端点。如果不同请求依赖不同的端点，先确认代理端的配置能否满足现有路由需求，再决定何时升级。</p>

<p lang="en">If you maintain a Vertex AI or Gemini integration, check whether callers pass an endpoint per request on this route before upgrading. If different requests depend on different endpoints, confirm that the proxy configuration can meet your routing needs before scheduling the upgrade.</p>
