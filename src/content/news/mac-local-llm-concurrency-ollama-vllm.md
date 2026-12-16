---
category: "coding"
summaryEn: "A published Mac mini test shows how Ollama’s parallel setting can affect queueing, with weight format and memory conditions that limit the comparison."
summaryZh: "一项 Mac mini 测试展示了 Ollama 并行设置对排队的影响，也说明了比较结果受到权重格式和内存条件的限制。"
tags: ["ollama", "vllm", "apple-silicon", "local-inference"]
titleEn: "Before switching local model servers, check Ollama’s parallel setting"
titleZh: "本地模型并发请求排队？先检查 Ollama 的并行设置"
type: "comparisons"
version: "Ollama 0.40.21; vLLM and vllm-metal 0.35.0"
verified: "2026-12-16"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-16T20:05:48+08:00"
sources: [{"title": "vLLM vs Ollama: I Sent 16 Requests at Once on My Mac. Ollama's Default Parallel Setting Made the Last One Wait 150 Seconds", "url": "https://dev.to/vladimir_beskorovainyi/vllm-vs-ollama-i-sent-16-requests-at-once-on-my-mac-ollamas-default-parallel-setting-made-the-42h1"}]
---
<p lang="zh-CN">如果多个 Agent 或脚本共用一台 Mac 上的 Ollama，先看请求有没有在排队，再决定是否更换推理服务。Vladimir Beskorovainyi 报告，在他的一次 16 个并发请求测试中，Ollama 使用默认并行设置时，第 16 个请求等待了 150 秒才出现首个 token。这个数字来自单次运行，不能当作其他机器的预期延迟。</p>

<p lang="en">When several agents or scripts share Ollama on a Mac, check for queued requests before deciding to switch inference servers. Vladimir Beskorovainyi reports that, in one run with 16 concurrent requests and Ollama’s default parallel setting, the sixteenth request waited 150 seconds for its first token. That is a single-run observation, not an expected latency for other machines.</p>

<p lang="zh-CN">作者使用的是 24GB 内存的 M4 Mac mini，运行 Qwen3-4B-Instruct-2507 的 4 位量化版本。机器同时运行着其他程序，并使用了 7–10GB 交换空间。他报告的总吞吐量分别为：vLLM 0.35.0 搭配 vllm-metal 0.35.0 每秒 195 token、Ollama 0.40.21 设置 16 个并行槽时每秒 120 token、Ollama 默认并行设置时每秒 26 token。两种服务的权重格式和量化程度不同，因此这些差距不能全部归因于服务引擎。</p>

<p lang="en">The author used a Mac mini M4 with 24 GB of memory and a 4-bit quantized version of Qwen3-4B-Instruct-2507. Other programs were running, and the machine was using 7–10 GB of swap. He reports aggregate throughput of 195 tokens per second for vLLM 0.35.0 with vllm-metal 0.35.0, 120 for Ollama 0.40.21 with 16 parallel slots, and 26 for Ollama with its default parallel setting. The servers used different weight formats and quantization levels, so the full gap cannot be attributed to the serving engines.</p>

<p lang="zh-CN">排查时，可以同时比较首 token 等待时间和所有请求的总吞吐量：前者更容易暴露排队，后者反映整批请求的处理速度。作者的 Ollama 对照组使用 <code>OLLAMA_NUM_PARALLEL=16</code>，两组都设置了 <code>OLLAMA_CONTEXT_LENGTH=2048</code>。他指出，Ollama 的并行槽各自占用上下文缓存，增加槽位需要权衡内存成本；vLLM 则使用共享的缓存池。单人使用时，他的建议是继续用 Ollama，多用户或多程序并发时再考虑调高并行度或换用 vLLM。</p>

<p lang="en">Compare time to first token alongside aggregate throughput: the former makes queueing easier to spot, while the latter describes how quickly the batch is processed. The author’s Ollama comparison used <code>OLLAMA_NUM_PARALLEL=16</code>, with <code>OLLAMA_CONTEXT_LENGTH=2048</code> in both configurations. He says Ollama allocates context cache to individual parallel slots, so adding slots entails a memory trade-off, whereas vLLM uses a shared cache pool. His recommendation is to keep Ollama for a single user and consider increasing parallelism or switching to vLLM for concurrent users or programs.</p>
