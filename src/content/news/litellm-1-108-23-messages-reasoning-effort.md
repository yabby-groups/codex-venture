---
category: "open-source"
summaryEn: "The LTS update can increase output token use for requests that rely on the default. LiteLLM recommends explicitly setting `reasoning_effort` to `medium` on non-Claude deployments that need to keep the previous behavior."
summaryZh: "沿用默认档位的请求在升级后可能消耗更多输出 token。非 Claude 部署若想维持原来的行为，官方建议显式将默认 `reasoning_effort` 设为 `medium`。"
tags: ["litellm", "messages-api"]
titleEn: "LiteLLM 1.108.23 raises the default adaptive thinking effort for `/v1/messages`"
titleZh: "LiteLLM 1.108.23 调高 `/v1/messages` 的默认推理档位"
editorial: {"score": 62, "tier": "standard", "audience": "vertical"}
published: "2026-12-03T12:00:59+08:00"
sources: [{"title": "1.108.23 (LTS)", "url": "https://github.com/BerriAI/litellm/releases/tag/v1.108.23"}]
---
<p lang="zh-CN">12 月 2 日发布的 LiteLLM 1.108.23 LTS 将 <code>/v1/messages</code> 的自适应思考默认档位从 <code>medium</code> 调到 <code>high</code>。<code>reasoning_effort</code> 控制模型的推理投入。按发布说明，依赖这个默认值的请求在升级后可能用掉更多输出 token，即使应用发来的请求没改。<a href="https://github.com/BerriAI/litellm/releases/tag/v1.108.23">发布说明</a></p>

<p lang="en">LiteLLM 1.108.23 LTS, released December 2, raises the default adaptive thinking effort for <code>/v1/messages</code> from <code>medium</code> to <code>high</code>. The <code>reasoning_effort</code> setting controls how much effort the model puts into reasoning. According to the release notes, requests that rely on the default may use more output tokens after the upgrade even if the application sends the same request. <a href="https://github.com/BerriAI/litellm/releases/tag/v1.108.23">Release notes</a></p>

<p lang="zh-CN">升级前，先核对哪些非 Claude 部署接收 <code>/v1/messages</code> 请求，再确认调用方有没有显式指定推理档位。如果这些请求一直沿用默认值，而你希望继续用 <code>medium</code>，就按官方建议为相应部署显式设置默认 <code>reasoning_effort</code> 为 <code>medium</code>。<a href="https://github.com/BerriAI/litellm/releases/tag/v1.108.23">官方升级提示</a></p>

<p lang="en">Before upgrading, identify the non-Claude deployments that serve <code>/v1/messages</code> and check whether callers specify an effort level. If those requests rely on the default and you want to keep them at <code>medium</code>, follow the release guidance and explicitly set the default <code>reasoning_effort</code> to <code>medium</code> on those deployments. <a href="https://github.com/BerriAI/litellm/releases/tag/v1.108.23">Official upgrade guidance</a></p>
