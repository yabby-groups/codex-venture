---
category: "models"
summaryEn: "A llama.cpp leaderboard reports what ran and how fast on one dual-GPU workstation. Readers with similar hardware can use it to shortlist models for their own tests."
summaryZh: "一份 llama.cpp 榜单公开了双卡工作站上跑通的配置和速度，硬件相近的读者可以据此挑选值得上机试跑的模型。"
tags: ["local-llm", "llama-cpp", "benchmarks", "vram", "nvme"]
titleEn: "A dual-GPU leaderboard tracks which local models run beyond VRAM"
titleZh: "双卡显存装不下时，用这份榜单筛选值得试跑的本地模型"
editorial: {"score": 64, "tier": "standard", "audience": "core"}
published: "2026-11-29T10:05:01+08:00"
sources: [{"title": "wzhaoMS/local-llm-leaderboard", "url": "https://github.com/wzhaoMS/local-llm-leaderboard"}]
---
<p lang="zh-CN">在 <code>local-llm-leaderboard</code> 的测试工作站上，显存装不下的部分模型仍可运行。据仓库说明，这些模型的专家权重可以放在系统内存中，或从 NVMe 硬盘流式读取。项目用启用 CUDA 的 llama.cpp，在一台配有 RTX PRO 6000 Blackwell（96 GB）、RTX 5090（32 GB）和 128 GB 系统内存的机器上评测开放权重模型，并公开在这套硬件上跑通的配置、速度和带 95% 区间的聚合分数。<a href="https://github.com/wzhaoMS/local-llm-leaderboard">项目仓库</a></p>

<p lang="en">Some models that exceed the available VRAM can still run on the <code>local-llm-leaderboard</code> workstation. According to the repository, those models can keep expert weights in system RAM or stream them from NVMe storage. The project benchmarks open-weight models with CUDA-enabled llama.cpp on one machine with a 96 GB RTX PRO 6000 Blackwell, a 32 GB RTX 5090, and 128 GB of system RAM. It publishes configurations that ran on that machine, speeds, and aggregate scores with 95% intervals. <a href="https://github.com/wzhaoMS/local-llm-leaderboard">Project repository</a></p>

<p lang="zh-CN">如果你的工作站配置接近，可以先用跑通的配置和速度缩小试跑范围，再拿自己的任务评估输出。项目采用同一套私有任务进行自动评分，公开的聚合分数只能反映模型在这组任务上的整体表现。要估算把权重放到内存或 NVMe 后会多等多久，还需要固定模型、量化和上下文等条件做对照。本文依据项目公开文档，未复跑榜单。</p>

<p lang="en">If your workstation is similar, use the working configurations and reported speeds to shortlist models, then judge the outputs on your own tasks. The project automatically grades models on the same private task set, so the public aggregates describe performance on that set. Estimating the extra wait from placing weights in RAM or on NVMe would require matched runs with the same model, quantization, and context. This article draws on the project’s public documentation and did not rerun the benchmarks.</p>
