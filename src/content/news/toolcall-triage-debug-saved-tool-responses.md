---
category: "open-source"
summaryEn: "Tool Call Triage offers a starting point for investigating missing tool calls in saved responses, probing local servers, and comparing recorded SDK behavior."
summaryZh: "Tool Call Triage 提供三个排查入口：检查保存的响应、探测本地服务，以及查看固定样例在不同 SDK 中的处理记录。"
tags: ["tool-calling", "local-models", "debugging"]
titleEn: "When tool calls disappear after HTTP 200, inspect the saved response"
titleZh: "服务返回 200，工具调用却消失了？先检查保存的响应"
type: "open-source"
version: "Early release; README verified 2026-12-22"
verified: "2026-12-23"
status: "current"
tested: false
project: "278d38c25ba49acc7b43284bec5f406f7fe04daf30fd7b7f974df5eb632147df"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-23T00:00:22+08:00"
sources: [{"title": "ace071203/toolcall-triage", "url": "https://github.com/ace071203/toolcall-triage"}]
---
<p lang="zh-CN">服务端返回了 HTTP 200，编码 Agent 却拿到空的工具调用列表时，可以先检查保存下来的响应。<a href="https://github.com/ace071203/toolcall-triage">Tool Call Triage</a> 的作者称，项目的 <code>inspect</code> 能定位响应中出问题的事件和字段，帮助维护本地模型服务、网关或 SDK 的开发者缩小排查范围。</p>

<p lang="en">When a server returns HTTP 200 but a coding agent receives an empty list of tool calls, the saved response is a useful place to start. The author of <a href="https://github.com/ace071203/toolcall-triage">Tool Call Triage</a> says its <code>inspect</code> command identifies the event and field where a response broke, helping developers maintaining local model servers, gateways, or SDKs narrow the investigation.</p>

<p lang="zh-CN">项目还提供 <code>doctor</code>，用合成请求探测本地服务；<code>clients</code> 则展示 15 个固定输入在五种 SDK 配置下的记录对照，不会把实时流量发送给这些 SDK。这个项目仍处于早期阶段：多数结果来自手写样例，作者只对一个本地模型服务器做过实时验证。<code>inspect</code> 的通过结果也不保证所有客户端都能接受该响应，更不能单独确认故障根因。项目需要 Node.js 24.12 或更新版本，无运行时依赖，采用 Apache 2.0 许可证。</p>

<p lang="en">The project also offers <code>doctor</code> to probe a local server with synthetic requests. Its <code>clients</code> command presents a recorded comparison of 15 fixed inputs across five SDK configurations; it does not send live traffic to those SDKs. This is an early release: most results come from hand-written fixtures, and the author reports live validation against one local model server. A pass from <code>inspect</code> does not guarantee that every client will accept a response or establish the root cause on its own. The project requires Node.js 24.12 or later, has no runtime dependencies, and is licensed under Apache 2.0.</p>
