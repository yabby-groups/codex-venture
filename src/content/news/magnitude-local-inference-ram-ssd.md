---
category: "open-source"
summaryEn: "Magnitude can use RAM and SSD space alongside the GPU for local inference. Loading the model and getting a response quickly are two separate checks."
summaryZh: "Magnitude 把系统内存和 SSD 也纳入本地推理的空间预算。试用时，可以分别检查模型能否加载和响应速度是否合用。"
tags: ["magnitude", "local-inference", "ssd"]
titleEn: "Magnitude uses RAM and SSD space when models outgrow VRAM"
titleZh: "模型塞不进显存，Magnitude 还能用内存和 SSD"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-12T08:10:39+08:00"
sources: [{"title": "magnitudedev/magnitude", "url": "https://github.com/magnitudedev/magnitude"}]
---
<p lang="zh-CN">模型放不进显存时，Magnitude 的项目文档给出了一种本地运行方案：让推理引擎把模型分布在 GPU、系统内存和 SSD 上。2026 年 12 月 7 日收录的仓库资料列出了 Apple Silicon、NVIDIA、AMD、Intel 和纯 CPU 路径。项目采用 Apache-2.0 许可证，安装入口在仓库首页。<a href="https://github.com/magnitudedev/magnitude">Magnitude 项目仓库</a></p>

<p lang="en">When a model exceeds your VRAM, Magnitude’s project documentation describes a way to run it locally by spreading the model across the GPU, system RAM, and SSD. The repository material recorded on December 7, 2026 lists Apple Silicon, NVIDIA, AMD, Intel, and CPU-only operation. The project uses the Apache 2.0 license and provides installer links on its repository page. <a href="https://github.com/magnitudedev/magnitude">Magnitude repository</a></p>

<p lang="zh-CN">在现有机器上试用时，可以先看目标模型能否加载，再计时看冷启动后多久出现第一个 token，以及后续生成有多快。项目资料说明了引擎能利用哪些存储层，具体机型和模型组合的交互速度仍需实测。</p>

<p lang="en">On your own machine, check whether the model loads first. Then time how long a cold start takes to produce the first token and how quickly the rest of the response follows. The project documentation describes the storage tiers the engine can use. Interactive performance still needs to be measured for your hardware and model.</p>
