---
category: "models"
summaryEn: "The Pixelary’s DGX Spark benchmark design shows what to check before using a throughput figure to judge how fast a local model will feel in chat."
summaryZh: "The Pixelary 用 DGX Spark 设计了一个高吞吐负载。拿类似跑分挑工作站时，先核对并发数，再找能反映单人聊天体验的两个指标。"
tags: ["local-inference", "benchmarks", "dgx-spark"]
titleEn: "A local model benchmark shows 1,000 tokens per second. How fast will your chat be?"
titleZh: "本地模型跑分写着每秒上千 token，你的聊天会有多快？"
type: "insights"
version: "The Pixelary benchmark finale, DGX Spark and Qwen 3.6 35B NVFP4"
verified: "2026-12-07"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-07T12:04:48+08:00"
sources: [{"title": "How to properly measure local LLM speed", "url": "https://blog.thepixelary.com/post/835211620290609152/how-to-properly-measure-llm-speed-finale"}]
---
<p lang="zh-CN">一张推理跑分截图写着每秒上千 token，先看它同时跑了几条请求。The Pixelary 的博文作者 mikepan 以 DGX Spark 上的 Qwen 3.6 35B NVFP4 为例，设计了一个追求高吞吐的合成负载。多条请求同时生成时，每条生成的 token 都计入总吞吐。这个数字回答的是机器合起来能产出多少文本，买来自己聊天还得看单条请求的表现。<a href="https://blog.thepixelary.com/post/835211620290609152/how-to-properly-measure-llm-speed-finale">The Pixelary 原文</a></p>

<p lang="en">When a benchmark screenshot shows four-digit tokens per second, check how many requests were running together. Writing at The Pixelary, mikepan designed a synthetic workload for high throughput using Qwen 3.6 35B NVFP4 on a DGX Spark. With multiple requests generating at once, every request contributes tokens to the total. That figure tells you how much text the machine can produce across requests. For a workstation you’ll chat with on your own, look for per-request results. <a href="https://blog.thepixelary.com/post/835211620290609152/how-to-properly-measure-llm-speed-finale">Original post at The Pixelary</a></p>

<p lang="zh-CN">比较单人体验时，先找两个数：提交后等多久看到第一个 token，以及开始输出后单条回复每秒生成多少 token。再核对上下文长度、量化版本和输出类型。短提示下续写散文的速度，未必能代表长对话里生成代码的速度。量化会改变模型权重的精度，也会影响所需内存，所以同名模型的两个跑分还要对得上具体版本。</p>

<p lang="en">For solo use, look for two numbers. Time to first token tells you how long you’ll wait before the reply starts. Per-request generation speed tells you how quickly it streams after that. Then check context length, quantization, and output type. Generating prose from a short prompt can behave differently from writing code deep into a conversation. Quantization changes weight precision and memory requirements, so match the actual variants when comparing scores for the same named model.</p>
