---
category: "models"
summaryEn: "On one older desktop with 32 GB of RAM and 8 GB of VRAM, Ionel Brulea reported 19.4 tokens per second for Qwen3-30B-A3B and 52.6 for Qwen3-8B."
summaryZh: "Ionel Brulea 在同一台配有 32 GB 内存和 8 GB 显存的旧主机上记录了两款模型的生成速度，分别是每秒 19.4 和 52.6 个 token。"
tags: ["qwen3", "ollama", "local-inference", "mixture-of-experts"]
titleEn: "A 19 GB Qwen3 model ran on a PC with 8 GB of VRAM. The 8B ran 2.7× faster"
titleZh: "8 GB 显存的旧电脑跑起了 19 GB 的 Qwen3，换成 8B 快了约 2.7 倍"
type: "comparisons"
version: "Qwen3-30B-A3B and Qwen3-8B in Brulea’s November 28, 2026 Ollama report, source checked December 11, 2026"
verified: "2026-12-12"
status: "current"
tested: false
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-12T00:00:19+08:00"
sources: [{"title": "MoE models: how a 30B LLM runs on a PC with 8 GB of VRAM", "url": "https://dev.to/ionel_brulea_e08988936646/moe-models-how-a-30b-llm-runs-on-a-pc-with-8-gb-of-vram-2b4"}]
---
<p lang="zh-CN">Ionel Brulea 在一台配有 i5-6600K、32 GB DDR4 和 8 GB RTX 3060 Ti 的台式机上用 Ollama 跑起了 Qwen3-30B-A3B。按他 11 月 28 日发表的记录，这个模型文件有 19 GB，整份放不进显存，生成速度为 19.4 token/s。同一台机器上的 Qwen3-8B 能完整放进显存，生成速度是 52.6 token/s，约为前者的 2.7 倍。<a href="https://dev.to/ionel_brulea_e08988936646/moe-models-how-a-30b-llm-runs-on-a-pc-with-8-gb-of-vram-2b4">Brulea 的运行记录</a></p>

<p lang="en">Ionel Brulea ran Qwen3-30B-A3B through Ollama on a desktop with an i5-6600K, 32 GB of DDR4, and an 8 GB RTX 3060 Ti. In his November 28 write-up, the 19 GB model file exceeded the card’s VRAM and the model generated 19.4 tokens per second. Qwen3-8B fit entirely on the same card and generated 52.6 tokens per second, about 2.7 times as fast. <a href="https://dev.to/ionel_brulea_e08988936646/moe-models-how-a-30b-llm-runs-on-a-pc-with-8-gb-of-vram-2b4">Brulea’s run report</a></p>

<p lang="zh-CN">Qwen3-30B-A3B 是混合专家模型。处理每个 token 时，模型只选部分专家参与计算，约 305 亿个参数中有约 33 亿个被激活。这个数字描述每个 token 用到的参数量，模型权重仍然需要存放。手上有类似配置，可以把这次记录当作一次成功运行的先例。要估算自己的速度和内存余量，还需要知道两边的量化版本、上下文长度和权重在 CPU 与 GPU 之间的分配方式。</p>

<p lang="en">Qwen3-30B-A3B is a mixture-of-experts model. It selects a subset of experts for each token, activating about 3.3 billion of its 30.5 billion parameters. That figure describes how many parameters take part per token, and the model weights still need storage. If you have similar hardware, this is one documented instance of the model running. Estimating your own speed and memory headroom would require the quantization variants, context lengths, and CPU/GPU weight placement for both runs.</p>

<p lang="zh-CN">Brulea 还提到一次一直没有结束的推理循环。用自己的任务比较两款模型时，可以给它们同样的输入和停止条件，分别记下首个 token 的等待时间、生成速度以及是否在时限内交出可用答案。这样才能判断多等的时间是否换来了自己需要的结果。</p>

<p lang="en">Brulea also mentioned a reasoning loop that never finished. To compare the models on your own work, give them the same input and stopping conditions. Record time to first token, generation speed, and whether each model delivers a usable answer within your time limit. Those observations let you judge what you get for the extra wait.</p>
