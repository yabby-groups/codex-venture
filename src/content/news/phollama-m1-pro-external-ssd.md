---
category: "open-source"
summaryEn: "The Phollama author’s demo ran a quantized Qwen4-35B-A3B on a 32 GB M1 Pro, keeping the model weights on an external USB SSD."
summaryZh: "Phollama 作者在 32 GB 的 M1 Pro 上演示了量化版 Qwen4-35B-A3B，模型权重留在外置 USB SSD 上。"
tags: ["phollama", "apple-silicon", "local-inference", "quantization"]
titleEn: "Phollama shows a 35B model running from an external SSD on an M1 Pro"
titleZh: "Phollama 演示在 M1 Pro 上直接从外置 SSD 跑 35B 模型"
type: "open-source"
version: "v0.6.0 demo"
verified: "2026-12-13"
status: "current"
tested: false
project: "da874c00643ff3acd90b830988ac375c452b1f7b34be495d4c46aac11b1f16aa"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-12-13T02:00:32+08:00"
sources: [{"title": "yuuichieguchi/Phollama", "url": "https://github.com/yuuichieguchi/Phollama"}]
---
<p lang="zh-CN">Phollama 的项目文档展示了一台配备 32 GB 内存的 M1 Pro Mac，直接从外置 USB SSD 运行 Qwen4-35B-A3B。演示使用 Phollama v0.6.0 和 Q2_K 量化，权重留在外置盘上，内置盘无需再存一份。对内置盘空间紧张的用户，这是可以拿自己的设备对照的一套配置。</p>

<p lang="en">Phollama’s documentation shows Qwen4-35B-A3B running directly from an external USB SSD on an M1 Pro Mac with 32 GB of memory. The demo uses Phollama v0.6.0 and Q2_K quantization. The weights stay on the external drive, so the internal drive needs no second copy. That gives Mac users short on internal storage a concrete setup to compare with their own.</p>

<p lang="zh-CN">项目作者报告，这套配置在实际聊天演示中达到每秒 30.9–33.3 个 token，内存占用为 12.91 GiB，未使用交换空间。估算自己的配置时，要把硬件、外置盘和量化方式一起考虑。这里的 Q2_K 会降低权重精度，回答质量是否够用，要用自己的任务判断。本文依据项目文档撰写，未独立运行。<a href="https://github.com/yuuichieguchi/Phollama">Phollama 项目与演示</a></p>

<p lang="en">The project author reports 30.9–33.3 tokens per second during the chat demo, with 12.91 GiB of RAM in use and no swap. Factor in the hardware, external drive, and quantization when judging how well the result might carry over. Q2_K lowers weight precision, so judge answer quality on the tasks you actually run. This account is based on project documentation without an independent run. <a href="https://github.com/yuuichieguchi/Phollama">Phollama project and demo</a></p>
