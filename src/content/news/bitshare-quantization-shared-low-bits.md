---
category: "models"
summaryEn: "BitShare reports lower perplexity than GPTQ at matched storage in 2- and 3-bit tests. Its two layouts differ in where the decoder finds the shared bits."
summaryZh: "BitShare 在同等存储预算的 2 bit 和 3 bit 对照中取得更低困惑度。两种布局的区别在于解码器去哪里读取共享位。"
tags: ["quantization", "local-inference", "llm-weights"]
titleEn: "BitShare gives sensitive weights more precision within the same bit budget"
titleZh: "BitShare 在相同位预算下给敏感权重留出更多精度"
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-11-29T23:01:58+08:00"
sources: [{"title": "BitShare: Sensitivity-Aware Binning and Bit Sharing for Compacting LLM Weight Storage", "url": "https://arxiv.org/abs/2611.28607"}]
---
<p lang="zh-CN">BitShare 在同一个量化组里给不同权重分配不同的精度。它按敏感程度将通道分成三档，让较不敏感的权重共享部分低位。作者报告，在相同存储预算下，两种 BitShare 布局在 WikiText-2 和 C4 的 2 bit、3 bit 设置下，困惑度都低于 GPTQ。</p>

<p lang="en">BitShare allocates precision unevenly within each quantization group. It sorts channels into three sensitivity bins and lets less sensitive weights share some low-order bits. At the same storage budget, the authors report lower perplexity than GPTQ for both BitShare layouts at 2 and 3 bits on WikiText-2 and C4.</p>

<p lang="zh-CN">BitShare-U 让每组沿用同一布局，解码时可以按固定位置取位。BitShare-N 在相同位预算下逐组选择布局。为本地工作站选模型时，可以用这些结果比较同等存储下的困惑度，再单独查看目标设备上对应推理内核的实测吞吐和延迟。<a href="https://arxiv.org/abs/2611.28607">arXiv 预印本</a></p>

<p lang="en">BitShare-U uses the same layout in every group, so the decoder can read bits from fixed positions. BitShare-N chooses a layout for each group within the same bit budget. For a local workstation, use these results to compare perplexity at matched storage, then check measured throughput and latency for the corresponding inference kernel on your hardware. <a href="https://arxiv.org/abs/2611.28607">arXiv preprint</a></p>
