---
category: "open-source"
summaryEn: "Loopy describes a self-hosted GGUF engine with OpenAI- and Anthropic-compatible HTTP APIs; its published comparisons use different methods across machines."
summaryZh: "Loopy 提供自托管 GGUF 推理接口，兼容 OpenAI 和 Anthropic HTTP API；项目公布的性能对照在不同机器上采用了不同方法。"
tags: ["gguf", "local-inference", "api"]
titleEn: "Loopy serves local GGUF models through two compatible APIs"
titleZh: "Loopy 为本地 GGUF 模型提供两种兼容 API"
editorial: {"score": 66, "tier": "standard", "audience": "core"}
published: "2026-12-18T02:00:44+08:00"
sources: [{"title": "itsthecsguy/loopy", "url": "https://github.com/itsthecsguy/loopy"}]
---
<p lang="zh-CN">想为本地 GGUF 模型提供 HTTP 接口的用户多了一个选择：Loopy 的 README 介绍了兼容 OpenAI 和 Anthropic 的 API，以及内置网页界面。项目称其推理引擎使用 Rust、CUDA 和 Apple Silicon Metal，并支持连续批处理、推测解码和通过内存映射加载权重。</p>

<p lang="en">Loopy offers another option for serving local GGUF models over HTTP. Its README describes OpenAI- and Anthropic-compatible APIs and an embedded web interface. The project says its inference engine uses Rust, CUDA and Apple Silicon Metal, with continuous batching, speculative decoding and memory-mapped weight loading.</p>

<p lang="zh-CN">项目也公布了与 llama.cpp 的性能对照，但不同机器的测试方法并不完全相同：RTX 5090 和 M1 Max 使用交错轮次，Mac mini M4 Pro 则将 Loopy 的五轮结果与此前保存的一次 llama.cpp 结果比较。这些是项目方的测试，适合帮助读者选择进一步验证的配置，不代表所有模型和硬件上的速度差异。功能说明与测试表见<a href="https://github.com/itsthecsguy/loopy">项目仓库</a>；本文依据文档介绍，未运行该工具。</p>

<p lang="en">The project also publishes comparisons with llama.cpp, but its methods differ by machine: the RTX 5090 and M1 Max tests used interleaved rounds, while the Mac mini M4 Pro comparison paired five Loopy rounds with one previously saved llama.cpp run. These project-reported results can help readers choose configurations to investigate; they do not establish a speed difference across every model and machine. See the <a href="https://github.com/itsthecsguy/loopy">repository</a> for the feature descriptions and benchmark tables. This article is based on documentation; we did not run the tool.</p>
