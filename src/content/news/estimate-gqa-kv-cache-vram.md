---
category: "coding"
summaryEn: "Estimate the KV cache for a GQA model before choosing a context length and concurrency level on a 24 GB GPU."
summaryZh: "用模型层数、KV 头数和缓存精度估算 GQA 模型的缓存占用，为 24 GB 显卡选择上下文长度和并发数。"
tags: ["inference", "kv-cache", "gqa", "vram"]
titleEn: "Why 4-bit weights can fit while a long context runs out of VRAM"
titleZh: "4 位模型装得下，长上下文为什么仍会爆显存"
type: "tutorials"
version: "GQA KV cache estimate"
verified: "2027-01-02"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2027-01-02T04:08:56+08:00"
sources: [{"title": "Why Long Contexts Blow Up a 24 GB GPU (Real GQA/MLA Math + Interactive 3D VRAM Calculator)", "url": "https://dev.to/warmmatcha25/why-long-contexts-blow-up-a-24-gb-gpu-real-gqamla-math-interactive-3d-vram-calculator-5dik"}]
---
<p lang="zh-CN">4 位量化后的模型权重能装进 24 GB 显存，不代表长上下文也能运行。生成时还要保存 KV 缓存：它为每层保存已有 token 的键和值，供后续 token 注意力计算使用。上下文越长、同时处理的序列越多，这部分占用就越大。</p>

<p lang="en">A model’s 4-bit weights may fit in 24 GB of VRAM while a long-context request still runs out of memory. Generation also needs a KV cache: it stores keys and values for earlier tokens in every layer so later tokens can attend to them. The cache grows with both context length and the number of sequences processed at once.</p>

<p lang="zh-CN">在<a href="https://dev.to/warmmatcha25/why-long-contexts-blow-up-a-24-gb-gpu-real-gqamla-math-interactive-3d-vram-calculator-5dik">原文</a>中，Matcha 给出分组查询注意力（GQA）模型的估算式：缓存字节数 = 2 × 层数 × KV 头数 × 每头维度 × 上下文 token 数 × 并发序列数 × 每个缓存元素的字节数。其中 2 对应键和值；FP16 元素按 2 字节、FP8 按 1 字节计算。代入模型和运行配置后，还要给权重及其他运行开销留出空间。</p>

<p lang="en">In the <a href="https://dev.to/warmmatcha25/why-long-contexts-blow-up-a-24-gb-gpu-real-gqamla-math-interactive-3d-vram-calculator-5dik">original article</a>, Matcha gives an estimate for grouped-query attention (GQA) models: cache bytes = 2 × layers × KV heads × head dimension × context tokens × concurrent sequences × bytes per cache element. The factor of 2 accounts for keys and values; use 2 bytes per FP16 element or 1 per FP8 element. After calculating the cache, leave room for weights and other runtime overhead.</p>

<p lang="zh-CN">例如，假设模型有 32 层、8 个 KV 头、每头 128 维，使用 FP16 缓存，在 32,768 token 和一个并发序列下，估算缓存约为 4 GiB；并发增至两个序列，估算值变为 8 GiB。遇到显存不足时，可先按实际配置分别试算缩短上下文或降低并发能节省多少。这个公式只估算缓存，不是完整显存预算；权重量化也不自动决定缓存精度。</p>

<p lang="en">For example, assume 32 layers, 8 KV heads, a head dimension of 128 and an FP16 cache. At 32,768 tokens with one concurrent sequence, the estimate is about 4 GiB; two sequences raise it to 8 GiB. When VRAM runs out, use the actual configuration to estimate the savings from a shorter context or lower concurrency. The formula covers the cache, not the full VRAM budget, and weight quantization does not automatically determine cache precision.</p>
