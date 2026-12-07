---
category: "open-source"
summaryEn: "Chinook’s README documents a configuration preview for its CUDA and ROCm engine. It lists the V100 and RX 6900 XT as targets and marks the P40 path experimental."
summaryZh: "Chinook 的文档给出了 CUDA 和 ROCm 路径及配置预览方式。V100 和 RX 6900 XT 是明确目标，P40 路径仍属实验性。"
tags: ["chinook", "gguf", "cuda", "rocm"]
titleEn: "Chinook previews GGUF settings on a V100 or RX 6900 XT"
titleZh: "用 Chinook 在 V100 或 RX 6900 XT 上预览 GGUF 配置"
type: "open-source"
version: "v0.3.0 (README reference)"
verified: "2026-12-07"
status: "current"
tested: false
project: "00f865899d68f5e8b5768c9501b126bccadbb8ec40d93ccbaa35d6870cf6581f"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-07T20:00:44+08:00"
sources: [{"title": "danexpo/chinook", "url": "https://github.com/danexpo/chinook"}]
---
<p lang="zh-CN">手上有 Tesla V100 或 Radeon RX 6900 XT，可以先看看 Chinook 会给目标 GGUF 模型选什么配置。项目 README 指向 v0.3.0，并说明构建完成后，可以在给 <code>llama-server</code> 指定 GGUF 路径时设置 <code>CHINOOK_EXPLAIN=1</code>，在加载权重前查看自动配置计划。<a href="https://github.com/danexpo/chinook">项目文档</a></p>

<p lang="en">If you have a Tesla V100 or Radeon RX 6900 XT, Chinook can show the configuration it would select for your GGUF model. The project README points to v0.3.0 and documents a preview mode. Once the engine is built, set <code>CHINOOK_EXPLAIN=1</code> when passing the GGUF path to <code>llama-server</code> to see the plan before the weights load. <a href="https://github.com/danexpo/chinook">Project documentation</a></p>

<p lang="zh-CN">试装前先核对架构。V100 走 CUDA Volta（<code>sm_70</code>），RX 6900 XT 走 ROCm HIP（<code>gfx1030</code>）。Tesla P40 属于 README 标为实验性的 Pascal 路径（<code>sm_61</code>）。预览能告诉你引擎准备怎样配置，模型能否顺利运行、实际有多快，仍需加载后验证。本文依据项目文档，未运行测试。</p>

<p lang="en">Check the architecture before building. The V100 uses the CUDA Volta path (<code>sm_70</code>), and the RX 6900 XT uses ROCm HIP (<code>gfx1030</code>). The Tesla P40 falls under the experimental Pascal path (<code>sm_61</code>). The preview shows how the engine plans to configure the run. Compatibility and speed still need to be checked with the model loaded. This coverage is based on the documentation, without a test run.</p>
