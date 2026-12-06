---
category: "open-source"
summaryEn: "Seppia documents two ways it makes room for a million-token context on a 24 GiB GPU: compressing the KV cache and, for Qwen4, streaming a table from system RAM."
summaryZh: "Seppia 的百万 token 配置涉及两笔内存开销：压缩 KV 缓存，以及把 Qwen4 的 n-gram 表留在主机内存。"
tags: ["seppia", "local-inference", "kv-cache", "cuda"]
titleEn: "How Seppia divides its million-token memory budget"
titleZh: "Seppia 的百万 token 配置，哪些数据留在主机内存？"
type: "insights"
version: "Early beta, repository documentation reviewed 2026-12-06"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-06T16:03:44+08:00"
sources: [{"title": "Anthropic banned me for creating my inference engine for Qwen 4", "url": "https://github.com/sfumato-ai/seppia"}]
---
<p lang="zh-CN">Seppia 把长上下文的两笔内存开销分开处理。按项目文档，推理引擎用 SealKV 压缩 KV 缓存，也就是模型为后续生成保留的上下文中间数据。对 Qwen4，它还把 n-gram 表留在主机内存中，运行时流式读取。算机器能不能装下这套配置时，显存和主机内存都要看。</p>

<p lang="en">Seppia handles two parts of the memory budget separately. The project documents using SealKV to compress the KV cache, the intermediate context data a model keeps for later generation. For Qwen4, it also keeps the n-gram table in system RAM and streams it as needed. Sizing a machine for that setup means looking at both GPU memory and system RAM.</p>

<p lang="zh-CN">仓库把单张 24 GiB GPU 容纳 1,048,576 个上下文 token 的说法限定在 Qwen4-35B-A3B 和 Inkling-2-Mini。项目自标早期 beta，命令行接口可能变动。本文只核对了文档中的内存布局。首个 token 要等多久、模型能否准确找回长输入中的细节，仍需要对应配置的运行记录。<a href="https://github.com/sfumato-ai/seppia">项目仓库</a></p>

<p lang="en">The repository’s claim of fitting 1,048,576 context tokens on a single 24 GiB GPU covers Qwen4-35B-A3B and Inkling-2-Mini. The project describes itself as an early beta and says the CLI may change. Our review covered the documented memory layout. Time to first token and reliable recall from a long prompt still need measurements for the relevant configuration. <a href="https://github.com/sfumato-ai/seppia">Project repository</a></p>
