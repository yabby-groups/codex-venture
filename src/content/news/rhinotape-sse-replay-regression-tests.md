---
category: "open-source"
summaryEn: "The MIT-licensed toolkit can replay a recorded SSE stream in CI and check tool calls against a fixed response."
summaryZh: "这个 MIT 许可工具能在 CI 中回放录好的 SSE 流，用固定的服务响应检查应用如何处理工具调用。"
tags: ["sse", "testing", "llm"]
titleEn: "rhinotape replays streamed LLM responses for regression tests"
titleZh: "rhinotape 把流式 LLM 响应录下来做回归测试"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-11-30T11:03:48+08:00"
sources: [{"title": "Hoaiduc195/rhinotape", "url": "https://github.com/Hoaiduc195/rhinotape"}]
---
<p lang="zh-CN">给流式聊天应用写回归测试时，可以把一段包含工具调用的服务响应录下来，让 CI 反复走同一条处理路径。rhinotape 的 README 说明，这个采用 MIT 许可证的项目支持录制和回放 HTTP 请求，以及同步和异步的 SSE 流，也支持对工具调用、token 用量和费用做断言。</p>

<p lang="en">A streaming chat app can record a response containing a tool call and have CI exercise the same handling path on every run. The README for rhinotape, an MIT-licensed project, documents recording and replay for HTTP and for both synchronous and asynchronous SSE streams. It also lists assertions for tool calls, token usage, and cost.</p>

<p lang="zh-CN">例如，可以用固定录制检查应用收到工具调用后有没有正确分派。要验证更换模型或提示词后，服务是否还会发出同样的调用，需要一条新请求。这里的能力描述来自项目文档，编辑部未运行。<a href="https://github.com/Hoaiduc195/rhinotape">rhinotape 项目仓库</a></p>

<p lang="en">A fixed recording can check whether the app dispatches a tool call correctly when it receives one. Checking whether the service still emits that call after a model or prompt change takes a fresh request. This account is based on the project documentation. We did not run the tool. <a href="https://github.com/Hoaiduc195/rhinotape">rhinotape repository</a></p>
