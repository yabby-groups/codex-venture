---
category: "open-source"
summaryEn: "Long’s demo lets developers preview its interface before connecting a model. In regular use, the app stores conversations locally and sends the model the context and tool results it needs."
summaryZh: "Long 提供无需接入模型的界面演示。正式使用时，会话保存在本机，模型仍会收到回答所需的上下文和工具结果。"
tags: ["coding-agents", "local-first", "demo"]
titleEn: "Try Long’s coding agent interface before adding an API key"
titleZh: "先不填 API 密钥，看看 Long 怎么展示代码 Agent 的操作"
type: "open-source"
version: "Repository documentation verified 2026-12-02"
verified: "2026-12-02"
status: "current"
tested: false
project: "5b8881b9962bb559a08b8daccb0488454ef9afa983f4e7f839e5974af4ebfdfd"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-02T20:00:42+08:00"
sources: [{"title": "yululiangcmr222-del/long", "url": "https://github.com/yululiangcmr222-del/long"}]
---
<p lang="zh-CN">想先看看一个代码 Agent 怎样展示文件改动和 Bash 命令，可以从 Long 的演示模式入手。项目 README 说明，Long 在本机运行，可通过网页或可选的 Electron 桌面客户端使用，并实时显示文件编辑和命令执行。按文档在启动网页服务前把 <code>HARNESS_MODE=demo</code> 写入 <code>.env</code>，就能体验界面，省去配置 API 密钥和向模型供应商发请求的步骤。<a href="https://github.com/yululiangcmr222-del/long">Long 项目与启动说明</a></p>

<p lang="en">Long has a demo mode for developers who want to see how a coding agent presents file edits and Bash commands. The README describes a locally run agent with a web client, an optional Electron desktop client, and live visibility into edits and command execution. Setting <code>HARNESS_MODE=demo</code> in <code>.env</code> before starting the web server lets you try the interface without configuring an API key or sending requests to a model provider. <a href="https://github.com/yululiangcmr222-del/long">Long repository and setup instructions</a></p>

<p lang="zh-CN">Long 采用 MIT 许可证，需要 Node.js 22.18 或更新版本及 npm。要执行命令还需要 Bash。接入 OpenAI 兼容服务后，可以在可信项目里先问一个只读问题，比如测试运行器在哪里配置。会话记录保存在本机，模型仍会收到回答所需的会话上下文和工具结果。本文依据项目文档，未运行演示或接入模型。</p>

<p lang="en">Long is MIT-licensed and requires Node.js 22.18 or later and npm. Command execution also requires Bash. Once you connect an OpenAI-compatible endpoint, a read-only question such as where the test runner is configured gives you a starting point in a trusted project. Conversation history is stored locally, and the model still receives the conversation context and tool results it needs to respond. This write-up is based on the project documentation. We did not run the demo or connect a model.</p>
