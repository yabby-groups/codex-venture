---
category: "open-source"
summaryEn: "The router keeps the Claude Code interface and sends requests to a provider you configure. Its NVIDIA NIM example requires your own API key, so check your account’s model access and quota before installing."
summaryZh: "这个路由器保留 Claude Code 的操作入口。按 README 配置 NVIDIA NIM 时，你需要自备 API 密钥，装之前可以先查清账户能用哪些模型、有多少额度。"
tags: ["claude-code", "model-routing", "nvidia-nim"]
titleEn: "Free Claude Code uses your provider account for model calls"
titleZh: "用 Free Claude Code 换模型，免费额度要查供应商账户"
type: "open-source"
version: "Repository documentation verified 2026-12-06"
verified: "2026-12-08"
status: "current"
tested: false
project: "9d67ce648f6a891927c40000a0c553d9941ecabd9e2fd694c6dc165955049364"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-08T08:11:35+08:00"
sources: [{"title": "Alishahryar1/free-claude-code", "url": "https://github.com/Alishahryar1/free-claude-code"}]
---
<p lang="zh-CN">Free Claude Code 让你继续从熟悉的 Claude Code 客户端发起请求，再由路由器把请求交给你配置的模型供应商。项目 README 以 NVIDIA NIM 为例，要求你先在 NVIDIA 创建 API 密钥，再把密钥填入路由器的管理界面。这个配置里，Claude Code 是操作入口，Free Claude Code 负责转发，模型调用走你的 NVIDIA 账户。</p>

<p lang="en">Free Claude Code lets you send requests from the familiar Claude Code client and routes them to a model provider you configure. The project README uses NVIDIA NIM as an example. You create an API key with NVIDIA and enter it in the router’s admin interface. In that setup, Claude Code is the interface, Free Claude Code forwards requests, and model calls use your NVIDIA account.</p>

<p lang="zh-CN">安装前，先向供应商核对目标模型是否对你的账户开放、是否需要绑卡、额度有多少以及何时重置。项目宣传的免费 token 总量无法用来估算单个账户能跑多少任务。维护者称路由支持工具调用，但本文基于 2026 年 12 月 6 日核对的仓库文档，未运行项目。选定的客户端和模型能否完成读文件、改文件、跑测试这一整套流程，仍需实测。<a href="https://github.com/Alishahryar1/free-claude-code">项目仓库</a></p>

<p lang="en">Before installing, check with the provider whether your account can access the model you want, whether you need a payment card, and how much usage you get before the quota resets. The project’s advertised total for free tokens tells you little about how many tasks your account can run. The maintainers list tool calling as supported. This article draws on repository documentation checked on December 6, 2026. We did not run the project, so whether a given client and model can read files, edit them, and run tests in one session remains unverified. <a href="https://github.com/Alishahryar1/free-claude-code">Project repository</a></p>
