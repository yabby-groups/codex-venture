---
category: "coding"
summaryEn: "A web simulator and hardware-detection CLI offer a first pass at choosing a local model, with estimates that still need real-world verification."
summaryZh: "网页模拟器和硬件检测工具可以帮助初筛本地模型，但内存与速度估算仍需实际运行验证。"
tags: ["local-models", "hardware", "memory"]
titleEn: "Check memory and context length before downloading a local model"
titleZh: "下载本地模型前，先看看内存和上下文能否装下"
type: "insights"
version: "README verified 2026-12-27"
verified: "2026-12-28"
status: "current"
tested: false
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-28T00:05:15+08:00"
sources: [{"title": "Can-I-Run-This-LLM: Physics-based local LLM VRAM and bandwidth matrix", "url": "https://github.com/Jybzer/can-i-run-llm"}]
---
<p lang="zh-CN">下载本地模型前，可以先用 <a href="https://github.com/Jybzer/can-i-run-llm">Can I Run This LLM?</a> 的网页模拟器查看从 4K 到 128K 上下文长度的内存与带宽矩阵。项目作者 Jybzer 还提供本地命令行工具，README 称它可以识别 NVIDIA、AMD、Intel 显卡、Apple Silicon 统一内存或系统 CPU 和内存，并生成 Ollama 与 llama-cli 命令。</p>

<p lang="en">Before downloading a model to run locally, <a href="https://github.com/Jybzer/can-i-run-llm">Can I Run This LLM?</a> offers a web simulator that lays out memory and bandwidth estimates across context lengths from 4K to 128K. Its author, Jybzer, also provides a local command-line tool; the README says it detects NVIDIA, AMD and Intel GPUs, Apple Silicon unified memory, or system CPU and RAM, then produces Ollama and llama-cli commands.</p>

<p lang="zh-CN">这张矩阵适合用来初筛：上下文长度决定模型一次能处理多少内容，而更长的上下文通常需要更多内存。带宽估算可以帮助比较选项，但不等于机器上的实测速度。本介绍基于项目文档，尚未运行工具或独立验证其估算。</p>

<p lang="en">The matrix is useful for an initial screen: context length determines how much content a model can handle at once, and longer contexts generally require more memory. Bandwidth estimates can help compare options, but they are not measured speeds on your machine. This overview is based on the project documentation; we have not run the tool or independently validated its estimates.</p>
