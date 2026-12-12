---
category: "open-source"
summaryEn: "The documented routes include CUDA and a CPU example that explicitly selects BF16. Weight compression is one part of the memory budget for running a model locally."
summaryZh: "AmaFloat 文档列出 CUDA 路径，以及需要显式指定 BF16 的 CPU 示例。判断模型能否装下，还要看完整推理时的内存峰值。"
tags: ["bf16", "local-inference", "weight-compression"]
titleEn: "AmaFloat targets local inference memory with lossless BF16 weight compression"
titleZh: "AmaFloat 用无损 BF16 权重压缩给本地推理省内存"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-12T18:00:37+08:00"
sources: [{"title": "AmaLS367/AmaFloat", "url": "https://github.com/AmaLS367/AmaFloat"}]
---
<p lang="zh-CN">如果一个 BF16 模型只差一点就能装进本机，AmaFloat 提供了一条保留原始权重的路线。项目 README 描述的压缩针对 BF16 权重，也就是以 16 位浮点格式存储的模型参数。按项目方的说法，解压后每一位都与原权重一致。<a href="https://github.com/AmaLS367/AmaFloat">AmaFloat 项目仓库</a></p>

<p lang="en">If a BF16 model is just over your machine’s memory limit, AmaFloat offers a way to keep its original weights. The project README describes compression for model parameters stored in the 16-bit BF16 floating-point format. The maintainers say decompression restores every weight bit for bit. <a href="https://github.com/AmaLS367/AmaFloat">AmaFloat repository</a></p>

<p lang="zh-CN">试用前先核对权重格式和推理入口。README 列出计算能力 7.5 及以上的 CUDA 路径，也给出一个 CPU 示例，用 mistral.rs 加载 Qwen3.5-0.8B 时要显式指定 BF16。项目还提供 amafloat-serve，本地应用可以通过其 OpenAI 兼容接口发起请求。</p>

<p lang="en">Check the weight format and inference runtime before trying it. The README lists a CUDA path for compute capability 7.5 and up. Its CPU example loads Qwen3.5-0.8B through mistral.rs and explicitly selects BF16. The project also documents amafloat-serve, which exposes an OpenAI-compatible API for local clients.</p>

<p lang="zh-CN">估算能否装下模型时，可把权重占用和目标上下文长度下的推理峰值分别核对。缓存和运行时缓冲区也占内存。项目方报告了内存和解码速度收益，实际容量仍应按手头模型、硬件和推理入口测量。</p>

<p lang="en">For a model that barely fits, check weight memory and peak memory at your target context length separately. Caches and runtime buffers also take space. The project reports memory and decoding gains. Measure capacity with the model, hardware, and runtime you plan to use.</p>
