---
category: "open-source"
summaryEn: "The experimental project supports LittleBit and LittleBit-2. A conventional quantization at the same file size gives local users a baseline for comparison."
summaryZh: "这个实验项目支持 LittleBit 和 LittleBit-2。想判断压缩是否划算，可以拿文件大小相近的常规量化模型作对照。"
tags: ["llama-cpp", "gguf", "quantization"]
titleEn: "littlebit-gguf runs sub-1-bit checkpoints with llama.cpp’s Q1_0 format"
titleZh: "littlebit-gguf 用 llama.cpp 的 Q1_0 格式跑亚 1 bit 模型"
type: "open-source"
version: "LittleBit and LittleBit-2 support documented as of 2026-12-02"
verified: "2026-12-04"
status: "current"
tested: false
project: "b031f107622050df3179b6cf2a73e3a132edef0ac2d378ce978297a06072bd61"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-04T06:00:08+08:00"
sources: [{"title": "GeniusDevam/littlebit-gguf", "url": "https://github.com/GeniusDevam/littlebit-gguf"}]
---
<p lang="zh-CN">littlebit-gguf 给想在 llama.cpp 里试跑亚 1 bit 模型的读者提供了一个入口。按维护者 GeniusDevam 的说明，项目目前支持 LittleBit 和 LittleBit-2 检查点，复用 llama.cpp 已有的 Q1_0 张量格式。README 将 NanoQuant 和混合专家模型（MoE）列为后续工作。<a href="https://github.com/GeniusDevam/littlebit-gguf">查看项目仓库</a></p>

<p lang="en">littlebit-gguf offers a way to try sub-1-bit models in llama.cpp. Maintainer GeniusDevam documents support for LittleBit and LittleBit-2 checkpoints using llama.cpp’s existing Q1_0 tensor format. The README lists NanoQuant and mixture-of-experts models as future work. <a href="https://github.com/GeniusDevam/littlebit-gguf">See the project repository</a></p>

<p lang="zh-CN">LittleBit 把每个线性层表示为两个较小的符号矩阵和三组缩放向量。Q1_0 中，每个 128 bit 块共用一个缩放值，每一位决定取该值的正数还是负数。维护者解释，块位于同一行内，因此可把该行的缩放因子合进块的缩放值。</p>

<p lang="en">LittleBit represents each linear layer with two smaller sign matrices and three scale vectors. In Q1_0, a 128-bit block shares one scale, and each bit selects its positive or negative value. The maintainer explains that because each block lies within a single row, the row’s scale can be folded into the block scale.</p>

<p lang="zh-CN">想判断压缩是否划算，可以找一份文件大小相近的常规量化模型作对照。维护者提醒，在相同文件大小下，常规量化仍可能是更合适的选择。本文依据项目文档，未运行检查点，实际内存占用和推理表现仍需实测。</p>

<p lang="en">To judge the trade-off, use a conventionally quantized model with a similar file size as the baseline. The maintainer cautions that conventional quantization may still be the better choice at that size. This report is based on the project documentation. We did not run the checkpoints, so actual memory use and inference performance remain unverified.</p>
