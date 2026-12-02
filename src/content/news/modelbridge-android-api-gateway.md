---
category: "open-source"
summaryEn: "ModelBridge documents a way to keep one API address in your IDE while an Android phone manages provider keys and handles HTTP 429 responses. Stream and tool-call continuity still need testing."
summaryZh: "ModelBridge 让 IDE 使用一个 API 地址，由 Android 手机管理上游密钥并处理 429 限流。切换时能否接续流式响应或工具调用，仍需验证。"
tags: ["android", "api-gateway", "rate-limits"]
titleEn: "ModelBridge puts API rate-limit failover on an Android phone"
titleZh: "ModelBridge 把 IDE 遇到限流时的供应商切换交给 Android 手机"
type: "open-source"
version: "Android 8+ per project README"
verified: "2026-12-02"
status: "current"
tested: false
project: "26d36944011fc91b078c6665bdeebb140e372639699cd47c7078b4862069dced"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-02T18:00:51+08:00"
sources: [{"title": "Shishir-ip/ModelBridge", "url": "https://github.com/Shishir-ip/ModelBridge"}]
---
<p lang="zh-CN">每次遇到模型供应商限流就得去 IDE 改配置？Shishir 的开源项目 ModelBridge 把多个供应商的 API 密钥放在 Android 手机上管理。按项目文档的设计，电脑上的 IDE 通过同一 Wi-Fi 请求手机提供的 OpenAI 兼容 API 地址，手机再把请求转发给上游云服务。上游返回 HTTP 429 限流响应时，项目文档描述的处理是让受限的密钥进入冷却，再切换到另一个供应商。</p>

<p lang="en">If a rate limit sends you back to your IDE settings to swap providers, Shishir’s open-source ModelBridge moves that routing decision to an Android phone. The project documents a setup in which the IDE calls one OpenAI-compatible API endpoint on the phone over Wi-Fi, and the phone forwards requests to cloud providers using the keys it stores. When an upstream provider returns HTTP 429, the documented behavior is to put the rate-limited key on cooldown and switch providers.</p>

<p lang="zh-CN">判断手边设备能否用上，先看手机是否运行 Android 8 或更新版本，以及 IDE 客户端能否指定自定义 API 地址（Base URL）和密钥。仓库示例使用局域网 HTTP 地址，项目采用 MIT 许可证。本文依据项目文档，流式回复中断或工具调用期间遇到限流时能否接续，仍需运行验证。<a href="https://github.com/Shishir-ip/ModelBridge">ModelBridge 项目仓库</a></p>

<p lang="en">To see whether your setup fits, check that the phone runs Android 8 or later and that your IDE client accepts a custom API base URL and key. The repository shows an HTTP endpoint on the local network and uses the MIT license. This account is based on the project documentation. Whether a stream or tool call can continue through a rate-limit switch still needs runtime testing. <a href="https://github.com/Shishir-ip/ModelBridge">ModelBridge repository</a></p>
