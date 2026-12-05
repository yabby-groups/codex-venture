---
category: "open-source"
summaryEn: "Unsloth Desktop adds Qwen4-35B-A3B in beta. The smallest GGUF is a 20.8 GB download, with an estimated 9.3 GB of runtime memory and SSD fallback for some model data."
summaryZh: "Unsloth Desktop 测试版支持 Qwen4-35B-A3B。最小 GGUF 要下载 20.8 GB，发布方估算运行内存约 9.3 GB，内存吃紧时部分模型数据会移到 SSD。"
tags: ["unsloth", "qwen4", "gguf", "local-inference"]
titleEn: "Running Qwen4 35B in Unsloth starts with a 20.8 GB download"
titleZh: "用 Unsloth 跑 Qwen4 35B，最小也要下载 20.8 GB"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-05T14:00:20+08:00"
sources: [{"title": "Qwen4 is here!", "url": "https://github.com/unslothai/unsloth/releases/tag/v0.1.929-beta"}]
---
<p lang="zh-CN">Unsloth 在 2026 年 12 月 4 日发布的 v0.1.929-beta 中，为 Windows、macOS 和 Linux 上的 Unsloth Desktop 加入了 Qwen4-35B-A3B 支持。danielhanchen 发布的说明把最小量化版本的运行内存估为约 9.3 GB，最小的 GGUF 文件 UD-IQ1_S 则要下载 20.8 GB。挑文件时，先在下载盘上为所选文件留出空间，再按对应版本的运行估算检查系统内存和显存。</p>

<p lang="en">Unsloth v0.1.929-beta, released December 4, 2026, adds Qwen4-35B-A3B support to Unsloth Desktop on Windows, macOS, and Linux. The release notes posted by danielhanchen put runtime memory for the smallest quantization at about 9.3 GB, while the smallest GGUF file, UD-IQ1_S, is a 20.8 GB download. Check free disk space against the file you choose, then check system RAM and GPU memory against the corresponding runtime estimate.</p>

<p lang="zh-CN">如果选 4 bit，发布说明给出的运行内存估算约为 24.1 GB，其中 UD-Q4_K_XL 的下载体积为 35.6 GB。Unsloth 会在系统内存充足时把模型的 engram 数据留在 RAM 里，内存紧张时则移到 SSD。若打算依赖这项回退机制，除了给下载文件留空间，还要检查 SSD 余量。模型标称支持 100 万 token 上下文，发布说明未给出跑满这一长度时的内存预算。<a href="https://github.com/unslothai/unsloth/releases/tag/v0.1.929-beta">Unsloth 发布说明</a></p>

<p lang="en">For 4-bit, the notes estimate about 24.1 GB of runtime memory and list UD-Q4_K_XL as a 35.6 GB download. Unsloth keeps the model’s engram data in system RAM when there’s room and moves it to SSD when memory is tight. If you expect to rely on that fallback, check how much SSD space will be free after the download. The model is listed with a 1-million-token context window, and the notes give no memory budget for using it at full length. <a href="https://github.com/unslothai/unsloth/releases/tag/v0.1.929-beta">Unsloth release notes</a></p>
