---
category: "open-source"
summaryEn: "The LTS patch changes what an explicit `none` does on Claude 5 requests. Opus 5.5, Fable, and Mythos deployments that receive it need `drop_params: true` to avoid HTTP 400 responses."
summaryZh: "这次 LTS 更新改变了 Claude 5 请求显式传入 `none` 时的行为。收到这个参数的 Opus 5.5、Fable 和 Mythos 部署需要设置 `drop_params: true`，否则会返回 HTTP 400。"
tags: ["litellm", "anthropic", "lts"]
titleEn: "LiteLLM 1.108.24 changes how Claude handles an explicit `none`"
titleZh: "LiteLLM 1.108.24 改变 Claude 请求中 `none` 的行为"
editorial: {"score": 69, "tier": "standard", "audience": "vertical"}
published: "2026-12-04T10:00:05+08:00"
sources: [{"title": "1.108.24 (LTS)", "url": "https://github.com/BerriAI/litellm/releases/tag/v1.108.24"}]
---
<p lang="zh-CN">LiteLLM 1.108.24 LTS 在 12 月 3 日发布。维护者在发布说明中写道，Claude 5 请求显式传入 <code>reasoning_effort: "none"</code> 时，现在会关闭 thinking。旧行为可能让 thinking 保持开启并产生相应用量费用。</p>

<p lang="en">LiteLLM released 1.108.24 LTS on December 3. According to the release notes, explicitly sending <code>reasoning_effort: "none"</code> on a Claude 5 request now turns thinking off. Previously, thinking could stay enabled and incur usage charges.</p>

<p lang="zh-CN">升级前先找出显式传 <code>none</code> 的调用，再核对它们落到哪些模型部署。发布说明要求，收到这一参数的 Opus 5.5、Fable 和 Mythos 部署须设置 <code>drop_params: true</code>，否则请求会返回 HTTP 400。做回归验证时，可以按实际部署重放这类请求，分别核对返回状态和可见的推理用量。</p>

<p lang="en">Before upgrading, identify callers that explicitly send <code>none</code> and check which deployments receive those requests. The release notes require <code>drop_params: true</code> on Opus 5.5, Fable, and Mythos deployments that receive the parameter. Otherwise, those requests return HTTP 400. For a regression check, replay a representative request against each affected deployment and check both the response status and any reported reasoning usage.</p>
