---
category: "coding"
summaryEn: "Codex CLI 0.177.3 makes GPT‑6.3 Astra the bundled default and adds support on Bedrock and Vertex AI. Check which controls your team’s setup guides still tell users to enable."
summaryZh: "Codex CLI 0.177.3 将 GPT‑6.3 Astra 设为内置默认模型，并支持在 Bedrock 和 Vertex AI 上使用。升级时可按后端复查团队指南里依赖的选项。"
tags: ["codex-cli", "gpt-6-3-astra", "amazon-bedrock", "google-vertex-ai"]
titleEn: "Codex CLI 0.177.3 brings Astra to Bedrock and Vertex AI and hides Fast mode on Vertex"
titleZh: "Codex CLI 0.177.3 为两个云后端加入 Astra，Vertex AI 隐藏快速模式"
blocks: [{"kind": "notice", "text": {"en": "Check model access in the cloud account you use with Codex. The release notes describe CLI support for both providers.", "zh": "请在 Codex 实际连接的云账户里核对模型访问权限。发布说明确认的是 CLI 对这两个后端的支持。"}, "title": {"en": "Account access", "zh": "账户访问权限"}}]
editorial: {"score": 62, "tier": "standard", "audience": "core"}
published: "2026-12-12T10:00:49+08:00"
sources: [{"title": "0.177.3", "url": "https://github.com/openai/codex/releases/tag/rust-v0.177.3"}]
---
<p lang="zh-CN">OpenAI 于 2026 年 12 月 11 日（UTC）发布 Codex CLI 0.177.3，将 GPT‑6.3 Astra 设为内置模型目录的默认模型，并让 Codex 用户可以通过 Amazon Bedrock 和 Google Vertex AI 使用它。</p>

<p lang="en">OpenAI released Codex CLI 0.177.3 on December 11, 2026 (UTC). GPT‑6.3 Astra is now the default in the bundled model catalog, and Codex can use it through Amazon Bedrock and Google Vertex AI.</p>

<p lang="zh-CN">升级后，两个后端都会隐藏不受支持的 Persistent reasoning（持续推理）选项，Vertex AI 还会隐藏 Fast mode（快速模式）。如果团队的配置指南里有打开这些选项的步骤，可以按所用后端复查。<a href="https://github.com/openai/codex/releases/tag/rust-v0.177.3">官方发布说明</a></p>

<p lang="en">After the upgrade, Codex hides unsupported Persistent reasoning options on both backends. It also hides Fast mode on Vertex AI. If your team’s setup guide tells users to enable these options, review those steps for the backend you use. <a href="https://github.com/openai/codex/releases/tag/rust-v0.177.3">Official release notes</a></p>
