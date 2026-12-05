---
category: "models"
summaryEn: "Unsloth lists a 20.8 GB download for its smallest Qwen4-35B-A3B quantization and reports a starting memory figure of about 9.3 GB. The release leaves the RAM and VRAM split unspecified."
summaryZh: "Unsloth 给出的最小 Qwen4-35B-A3B 量化包要下载 20.8 GB，报告的运行内存起点约为 9.3 GB。发布说明未给出 RAM 与显存的具体配比。"
tags: ["unsloth", "qwen4", "gguf", "local-inference"]
titleEn: "Qwen4-35B-A3B in Unsloth: What 20.8 GB and 9.3 GB Measure"
titleZh: "下载 Unsloth 的 Qwen4-35B-A3B 前，分清 20.8 GB 和 9.3 GB"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-05T08:10:34+08:00"
sources: [{"title": "Qwen4", "url": "https://github.com/unslothai/unsloth/releases/tag/v0.1.927-beta"}]
---
<p lang="zh-CN">Unsloth 在 2026 年 12 月 4 日发布的 v0.1.927-beta 中加入了 Qwen4-35B-A3B 的本地运行支持。用 Unsloth Desktop 下载前，先看选中的 GGUF 文件。发布说明列出的最小量化包 UD-IQ1_S 要下载 20.8 GB。约 9.3 GB 则是 Unsloth 为最小量化版本报告的运行内存起点。</p>

<p lang="en">Unsloth added local support for Qwen4-35B-A3B in v0.1.927-beta on December 4, 2026. Before downloading it for Unsloth Desktop, check the specific GGUF file you want. The release notes list the smallest quantized file, UD-IQ1_S, as a 20.8 GB download. About 9.3 GB is the starting memory figure Unsloth reports for running its smallest quantization.</p>

<p lang="zh-CN">型号中的 35B 和 A3B 分别指 350 亿总参数和约 30 亿活跃参数。这是个混合专家模型，每处理一个 token 只启用部分参数。要估算下载量，仍要看所选文件。Unsloth 列出的 4 位 UD-Q4_K_XL 下载量就达到 35.6 GB。</p>

<p lang="en">The 35B and A3B in the name refer to 35 billion total parameters and about 3 billion active parameters. The model uses a mixture-of-experts design, activating only a subset of its parameters for each token. For download planning, use the size of the file you choose. Unsloth lists its 4-bit UD-Q4_K_XL file at 35.6 GB.</p>

<p lang="zh-CN">按 Unsloth 的说明，内存充足时会把名为 engram 的模型组件放在 RAM 里，内存紧张时则移到 SSD。发布说明给出了这个加载条件，但没有交代约 9.3 GB 对应的 RAM 与显存配比。判断自己的机器能否运行时，先确认所选量化版本的加载条件，再用文件大小估算下载量。<a href="https://github.com/unslothai/unsloth/releases/tag/v0.1.927-beta">Unsloth 发布说明</a></p>

<p lang="en">Unsloth says it keeps a model component called the engram in RAM when there’s room and moves it to SSD when memory is tight. The release notes describe that behavior but leave the RAM and VRAM split behind the roughly 9.3 GB figure unspecified. To judge whether your machine can run the model, check the loading requirements for your chosen quantization, then use the file size to budget the download. <a href="https://github.com/unslothai/unsloth/releases/tag/v0.1.927-beta">Unsloth release notes</a></p>
