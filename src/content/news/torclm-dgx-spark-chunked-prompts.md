---
category: "open-source"
summaryEn: "The pre-alpha server runs Qwen3-8B on GB10 hardware and splits long prompts into chunks so concurrent requests can keep moving."
summaryZh: "这个面向 GB10 机器的预 Alpha 服务可运行 Qwen3-8B，并将长提示分块处理，让同机的并发请求继续推进。"
tags: ["torclm", "dgx-spark", "local-inference", "qwen3"]
titleEn: "TorcLM splits long prompts to keep requests moving on DGX Spark"
titleZh: "TorcLM 在 DGX Spark 上分块处理长提示，让其他请求继续跑"
editorial: {"score": 63, "tier": "standard", "audience": "vertical"}
published: "2026-12-07T22:00:46+08:00"
sources: [{"title": "torclm/torclm", "url": "https://github.com/torclm/torclm"}]
---
<p lang="zh-CN">几条 Agent 请求共用一台 DGX Spark 时，TorcLM 0.1.0 会把长提示切成块，让其他请求能在块与块之间继续推进。项目 README 将这套调度称为连续批处理，也就是让进行中的请求共享 GPU 推理步。服务只加载一份 Qwen3-8B，通过兼容 OpenAI Chat Completions 的接口提供流式或非流式响应。<a href="https://github.com/torclm/torclm">项目仓库</a></p>

<p lang="en">When several agent requests share a DGX Spark, TorcLM 0.1.0 splits long prompts into chunks so other requests can make progress between chunks. The project README describes this as part of continuous batching, where active requests share GPU inference steps. The server loads one copy of Qwen3-8B and serves streaming or non-streaming responses through an OpenAI-compatible Chat Completions endpoint. <a href="https://github.com/torclm/torclm">Project repository</a></p>

<p lang="zh-CN">按项目文档，超过容量的请求会排队，客户端断开后，其请求会在一个推理步内停止占用计算。文档还称，可复现模式可让同一请求在并发组合变化时得到逐位相同的输出，可用来核对回归测试结果。这个预 Alpha 版本面向运行 aarch64 Linux 的 DGX Spark 或其他 GB10 机器，要求 NVIDIA 580 或更新驱动。本文依据项目文档，未运行引擎或测量混合请求的延迟。</p>

<p lang="en">The project says requests queue when the server reaches capacity and stop consuming compute within one inference step after a client disconnects. It also documents a reproducible mode designed to give the same request bit-identical output as the mix of concurrent requests changes, which can help when checking regressions. The pre-alpha release targets DGX Spark or other GB10 machines running aarch64 Linux with NVIDIA driver 580 or later. This write-up is based on the project documentation, without an engine run or latency measurements for mixed requests.</p>
