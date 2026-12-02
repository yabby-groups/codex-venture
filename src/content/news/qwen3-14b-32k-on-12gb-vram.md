---
category: "models"
summaryEn: "In The Stack Sentinel’s Windows benchmark, Qwen3 14B fit 32K tokens with either quantized KV cache. The q4_0 configuration left about 1.3 GB more headroom than q8_0."
summaryZh: "The Stack Sentinel 的 Windows 测试中，Qwen3 14B 用两种量化 KV 缓存都能装下 32K token，其中 q4_0 比 q8_0 多留约 1.3 GB 显存。"
tags: ["llama-cpp", "qwen3", "kv-cache", "local-inference"]
titleEn: "How Qwen3 14B reached 32K context on a 12 GB GPU"
titleZh: "Qwen3 14B 怎么在 12 GB 显卡上跑到 32K 上下文"
blocks: [{"kind": "notice", "text": {"en": "The lab counted a configuration as fitting when llama.cpp allocated no more than 11.24 GB on the GPU, including model weights, KV cache, and compute buffers. Windows and the CUDA runtime accounted for 0.75 GB of the card’s reported 11.99 GB.", "zh": "测试把 11.24 GB 作为 llama.cpp 的显存上限，模型权重、KV 缓存和计算缓冲区都算在内。显卡报告的 11.99 GB 中，有 0.75 GB 留给 Windows 桌面和 CUDA 运行时。"}, "title": {"en": "The usable budget on this 12 GB card", "zh": "这张 12 GB 卡的可用显存"}}]
type: "stories"
version: "llama.cpp b12723 on Windows, tested November 25, 2026"
verified: "2026-12-02"
status: "current"
tested: false
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-12-02T12:04:11+08:00"
sources: [{"title": "Local LLMs on 12 GB of VRAM: what fits and how fast", "url": "https://thestacksentinel.com/lab/12gb-vram"}]
---
<p lang="zh-CN">同一张 RTX 4070 SUPER 上，Qwen3 14B Q4_K_M 用 f16 KV 缓存装下 16,384 token 时占用 10.9 GB。把缓存换成 q8_0，32,768 token 也能装下，占用 11.0 GB。换成 q4_0，同样的 32,768 token 只需 9.7 GB。KV 缓存保存模型处理过的 token 对应的注意力数据，长文档装得越多，这部分显存开销就越值得单独看。</p>

<p lang="en">On the same RTX 4070 SUPER, Qwen3 14B Q4_K_M used 10.9 GB at 16,384 tokens with an f16 KV cache. Switching to q8_0 let it fit 32,768 tokens at 11.0 GB. With q4_0, the same 32,768 tokens took 9.7 GB. The KV cache holds attention data for tokens the model has already processed, so its memory cost matters more as you feed the model longer documents.</p>

<p lang="zh-CN">这是 The Stack Sentinel 在 2026 年 11 月 25 日记录的一轮 Windows 测试，使用 llama.cpp b12723，模型各层均放在 GPU 上。同轮测试里，Qwen3 1.7B Q4_K_M 和 Gemma 4 12B Q4_0 用三种缓存精度都能装下 32,768 token，最高分别占用 4.9 GB 和 8.2 GB。对这两款模型，在这套环境里无需为了达到 32K 专门降低缓存精度。</p>

<p lang="en">The Stack Sentinel ran the test on Windows on November 25, 2026, using llama.cpp b12723 with every model layer on the GPU. Qwen3 1.7B Q4_K_M and Gemma 4 12B Q4_0 both fit 32,768 tokens at all three cache precisions. Their highest reported memory use was 4.9 GB and 8.2 GB, respectively. On this setup, both could reach 32K with the f16 cache.</p>

<p lang="zh-CN">给 14B 模型选缓存时，可以把显存余量、读入提示的速度、生成速度分开看。以本轮的 11.24 GB 上限计算，32K 的 q8_0 约剩 0.24 GB，q4_0 约剩 1.54 GB。用 f16 时，14B 模型在已有 16,384 token 的上下文中生成，比空上下文慢 20.6%。横跨三款模型的比较还显示，降低缓存精度后，提示读入和生成的速度变化方向可以不同。这轮测试覆盖容量和吞吐，回答质量仍需用自己的长文档验证。<a href="https://thestacksentinel.com/lab/12gb-vram">原始测试</a></p>

<p lang="en">For the 14B model, track memory headroom, prompt processing speed, and generation speed separately. Against the lab’s 11.24 GB ceiling, q8_0 at 32K left about 0.24 GB, while q4_0 left about 1.54 GB. With f16, the 14B model generated 20.6% slower with 16,384 tokens already in context than with an empty context. Across the three models, lower cache precision could move prompt processing and generation speeds in different directions. The lab measured fit and throughput. Use your own long documents to check answer quality. <a href="https://thestacksentinel.com/lab/12gb-vram">Original benchmark</a></p>
