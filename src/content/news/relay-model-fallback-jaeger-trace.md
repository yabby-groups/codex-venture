---
category: "coding"
summaryEn: "Relay’s local simulator uses two deterministic endpoints to show where a failed model request goes. The simulator needs no provider credentials."
summaryZh: "Relay 用两个行为固定的测试端点演示模型回退。开发者无需供应商凭据，就可以在本地查看失败请求的去向。"
tags: ["model-routing", "jaeger", "observability"]
titleEn: "Relay’s local simulator shows primary endpoint failure and backup takeover in one Jaeger trace"
titleZh: "Relay 本地模拟器在同一条 Jaeger 追踪中演示首选端点失败与备用端点接手"
editorial: {"score": 65, "tier": "standard", "audience": "core"}
published: "2026-12-13T18:00:15+08:00"
sources: [{"title": "Prathin23/ai-inference-gateway", "url": "https://github.com/Prathin23/ai-inference-gateway"}]
---
<p lang="zh-CN">首选模型端点失败后，备用端点到底有没有接手？Relay 的 README 介绍了一套本地模拟器，用两个行为固定的测试端点演示回退。在 Jaeger 的请求追踪里，可以沿着同一次请求查看首选端点失败和备用端点接手这两个环节。文档还展示了并排查看两路回复的方式。<a href="https://github.com/Prathin23/ai-inference-gateway">项目文档</a></p>

<p lang="en">When the primary model endpoint fails, does the backup actually get the request? Relay’s README describes a local simulator that demonstrates fallback with two deterministic test endpoints. In Jaeger, a request-tracing tool, you can follow the same request from the primary endpoint’s failure to the backup taking over. The documentation also shows a side-by-side view of the two responses. <a href="https://github.com/Prathin23/ai-inference-gateway">Project documentation</a></p>

<p lang="zh-CN">模拟器需要 Docker Compose v2 和 Python 3.11 或更高版本，无需模型供应商凭据。首次构建会下载 MiniLM 权重和词表。文档还列出了用两个独立 Ollama 容器运行网关的方式。这里介绍的是 README 描述的模拟场景，未实际运行或查看追踪结果。</p>

<p lang="en">The simulator requires Docker Compose v2 and Python 3.11 or later. It needs no model provider credentials, though the initial build downloads MiniLM weights and a token vocabulary. The README also describes running the gateway with two independent Ollama containers. This account covers the documented simulation, without a local run or inspection of its traces.</p>
