---
category: "models"
summaryEn: "Price a batch of requests using Hetzner’s three GLM 5.3 Flash token rates, then check usage limits and what the provider says about EU hosting and retention."
summaryZh: "用 GLM 5.3 Flash 的普通输入、缓存输入和输出三档价格估算一批请求，再核对 Hetzner 的用量上限、欧盟托管和数据留存声明。"
tags: ["hetzner", "inference-api", "glm-5-3-flash", "pricing"]
titleEn: "How to estimate a batch of requests on Hetzner’s EU-hosted inference API"
titleZh: "用 Hetzner 的欧盟托管推理 API，一批请求怎么估价？"
type: "insights"
version: "GLM 5.3 Flash public pricing, reviewed December 1, 2026"
verified: "2026-12-02"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-02T08:05:19+08:00"
sources: [{"title": "Hetzner Inference API", "url": "https://www.hetzner.com/ai/inference-api"}]
---
<p lang="zh-CN">拿应用的实际用量给 Hetzner Inference API 估价时，把 token 分成三栏。以 GLM 5.3 Flash 为例，官方页面列出的每百万 token 未税价格是普通输入 0.10 欧元、命中缓存的输入 0.025 欧元、输出 0.40 欧元。提示词、附件和随请求发送的聊天历史都计入输入，模型回复计入输出。<a href="https://www.hetzner.com/ai/inference-api">Hetzner 官方价格页</a></p>

<p lang="en">When pricing your app’s traffic on the Hetzner Inference API, split tokens into three buckets. For GLM 5.3 Flash, Hetzner lists €0.10 per million regular input tokens, €0.025 per million cached input tokens, and €0.40 per million output tokens, all before VAT. Prompts, attachments, and any chat history sent with the request count as input. Model responses count as output. <a href="https://www.hetzner.com/ai/inference-api">Hetzner pricing page</a></p>

<p lang="zh-CN">假设一批请求共有 100 万输入 token，其中 40 万命中缓存，另外生成 20 万输出 token。按上述单价，三项分别是 0.06、0.01 和 0.08 欧元，合计 0.15 欧元，未含税。同一批请求如果没有缓存命中，估算是 0.18 欧元。用自己的请求量替换示例数字，缓存命中率未知时可以先按普通输入做预算，再单独算一版有命中的情况。</p>

<p lang="en">Suppose a batch uses one million input tokens, 400,000 of them cached, and generates 200,000 output tokens. At the listed rates, those three buckets cost €0.06, €0.01, and €0.08, for a total of €0.15 before VAT. With zero cache hits, the same batch would cost an estimated €0.18. Substitute your own traffic figures. If your cache hit rate is unknown, price all input at the regular rate first and calculate a separate scenario with cache hits.</p>

<p lang="zh-CN">预算合适后，再查模型目录能否覆盖业务、OpenAI 兼容接口能否满足现有客户端的调用需求，以及用量上限能设到什么水平。Hetzner 称模型在自有数据中心运行，数据留在欧盟，并称聊天记录和生成内容不留存、不用于训练。如果项目有明确的数据处理要求，再对照适用条款核实这些承诺覆盖哪些数据。本篇为官网资料分析，未发起 API 请求。<a href="https://www.hetzner.com/ai/inference-api">Hetzner Inference API</a></p>

<p lang="en">If the estimate fits your budget, check the model catalog against your workload, the OpenAI-compatible interface against the calls your client makes, and the usage limit you can set. Hetzner says the models run in its own data centers, data stays in the EU, and chat histories and generated output are neither retained nor used for training. If your project has specific data-handling requirements, read the applicable terms to see what those commitments cover. This analysis uses Hetzner’s public product page. We made no API calls. <a href="https://www.hetzner.com/ai/inference-api">Hetzner Inference API</a></p>
