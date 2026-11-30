---
category: "models"
summaryEn: "MixFold avoids widening certain low-bit weights during decoding. On one Snapdragon NPU, the preprint’s authors report faster Qwen3 decoding and more tokens per joule at matched bits per weight."
summaryZh: "MixFold 让部分低位宽权重在解码时免于展开。作者在一款骁龙 NPU 上以相同的每权重位数对照，测得 Qwen3 解码更快，每焦耳生成的 token 也更多。"
tags: ["mixfold", "quantization", "mobile-inference", "hexagon"]
titleEn: "MixFold shows why 3-bit weights can still decode slowly on a phone"
titleZh: "手机模型压到 3 位为何未必更快？MixFold 追到了解码时的格式转换"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-30T14:32:35+08:00"
sources: [{"title": "MixFold: Sub-4-Bit Mixed-Precision LLM Inference via Output-Channel Grouping on Mobile NPUs", "url": "https://arxiv.org/abs/2611.26976"}]
---
<p lang="zh-CN">手机模型换成 3 位权重后，如果 NPU 在解码时还要把权重展开成更宽的格式，转换开销就可能抵消低位宽带来的速度收益。Vinnam Kim 等人在 11 月 24 日修订的 MixFold 预印本中，用原生整数运算处理 3 位和完全对称的 2 位权重，并沿 NPU 矩阵单元的分块边界给输出通道分组。同一个计算块只用一种数据类型，同一层里的不同组则可以用不同精度。<a href="https://arxiv.org/abs/2611.26976">MixFold 预印本</a></p>

<p lang="en">Switching a phone model to 3-bit weights may leave decoding speed unchanged if the NPU still has to expand those weights to a wider format. In the November 24 revision of the MixFold preprint, Vinnam Kim and colleagues describe using native integer operations for 3-bit and perfectly symmetric 2-bit weights. They group output channels along the NPU’s matrix-tile boundaries, keeping one datatype per tile while allowing different groups within a layer to use different precisions. <a href="https://arxiv.org/abs/2611.26976">MixFold preprint</a></p>

<p lang="zh-CN">在 Snapdragon 8 Elite Gen 5 的 Hexagon NPU 上，作者用 Qwen3 系列模型与 llama-cpp 的 Hexagon 后端对照。在每个权重平均位数相同的条件下，MixFold 的解码速度为对照的 1.16 至 1.41 倍，每焦耳生成的 token 数为 1.5 至 4.3 倍，准确率相当或更高。这些数字对应论文测试的平台和配置。给端侧应用选格式时，可以先查后端是否在解码时展开权重，再在目标设备上并排比较准确率、解码速度和每焦耳 token 数。</p>

<p lang="en">The authors compared MixFold with the llama-cpp Hexagon backend across the Qwen3 family on the Snapdragon 8 Elite Gen 5’s Hexagon NPU. At matched bits per weight, they report 1.16 to 1.41 times the decoding speed and 1.5 to 4.3 times as many tokens per joule, with comparable or higher accuracy. Those figures apply to the tested platform and configurations. When choosing an on-device format, check whether the backend expands weights during decoding, then compare accuracy, decoding speed, and tokens per joule on the device you plan to use.</p>
