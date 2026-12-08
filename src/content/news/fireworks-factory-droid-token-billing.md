---
category: "coding"
summaryEn: "The Fireworks on Factory guide documents how to connect Droid to a Fireworks endpoint with your own key. The basic setup incurs Fireworks inference charges, with a separate paid plan required for optional Nexus Auto."
summaryZh: "Fireworks 的接入说明给出了 Droid 自带密钥的配置入口。基础接入的推理由 Fireworks 计费，只有用到可选的 Nexus Auto 才需要付费 Nexus 计划。"
tags: ["factory-droid", "fireworks-ai", "byok", "inference-billing"]
titleEn: "Factory Droid is free for individuals. Fireworks bills for inference"
titleZh: "Factory Droid 个人版免费，模型调用由 Fireworks 按 token 收费"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-09T04:00:36+08:00"
sources: [{"title": "fw-ai-external/fireworks_on_factory", "url": "https://github.com/fw-ai-external/fireworks_on_factory"}]
---
<p lang="zh-CN">Fireworks on Factory 的接入说明写明，Factory Droid 个人版可免费使用，接入 Fireworks 托管的开放权重模型后，推理调用由 Fireworks 按 token 收费。基础接入用普通 Fireworks API 密钥即可。文档另列的 Nexus Auto 是可选功能，需要付费 Nexus 计划。</p>

<p lang="en">According to the Fireworks on Factory setup guide, Factory Droid is free for individual developers, and Fireworks bills inference by the token when Droid calls its hosted open-weight models. A standard Fireworks API key is enough for the basic setup. The guide’s optional Nexus Auto feature requires a paid Nexus plan.</p>

<p lang="zh-CN">Droid 通过自带密钥的方式连接 Fireworks 的 OpenAI 兼容端点。仓库 README 指向 <code>examples/factory-settings.json</code>，供使用 CLI 的开发者对照自己的 <code>~/.factory/settings.json</code>。配置路径和计费范围来自项目文档，连通性未经实测。<a href="https://github.com/fw-ai-external/fireworks_on_factory">Fireworks on Factory 接入说明</a></p>

<p lang="en">Droid connects to Fireworks’ OpenAI-compatible endpoint using your Fireworks key. The README points CLI users to <code>examples/factory-settings.json</code> as a reference for their own <code>~/.factory/settings.json</code>. The configuration path and billing details come from the project guide. The connection has yet to be tested for this report. <a href="https://github.com/fw-ai-external/fireworks_on_factory">Fireworks on Factory setup guide</a></p>
