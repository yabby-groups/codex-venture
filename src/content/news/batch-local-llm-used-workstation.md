---
category: "open-source"
summaryEn: "A published experiment on an HP Z440 compares local models under batch workloads, with scripts and hardware details available for inspection."
summaryZh: "一项公开实验在 HP Z440 上比较批量运行的本地模型，并提供脚本与硬件配置供读者查阅。"
tags: ["local-ai", "batch-inference", "llama-cpp"]
titleEn: "A used workstation puts local models to work in batches"
titleZh: "旧工作站批量跑本地模型：作者比较了速度与答题成绩"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-29T06:00:20+08:00"
sources: [{"title": "Zaky63/ia-locale-a-lotti", "url": "https://github.com/Zaky63/ia-locale-a-lotti"}]
---
<p lang="zh-CN">一台 2014 年的 HP Z440 工作站，加上一张 16 GB 显存的 RTX 5060 Ti，能否处理需要留在本地的文档？<a href="https://github.com/Zaky63/ia-locale-a-lotti">项目作者的批量推理实验</a>给出的回答是可以：在其测试中，35B 参数的混合专家模型用约七分之一的时间完成了与 125B 模型接近的工作。这个结果是作者对特定测试的概括，不能直接推广到所有文档任务。</p>

<p lang="en">Can a 2014 HP Z440 workstation with a 16 GB RTX 5060 Ti process documents that need to stay on premises? In the <a href="https://github.com/Zaky63/ia-locale-a-lotti">project author's batch inference experiment</a>, a 35B mixture-of-experts model completed work comparable to a 125B model in roughly one-seventh of the time. That is the author's summary of a particular set of tests, not a result that can be generalized to every document task.</p>

<p lang="zh-CN">作者公布了脚本、题目列表和配置：机器有 32 GB 内存，使用 llama.cpp，超过内存容量的模型通过内存映射从 NVMe 磁盘读取权重。第二轮测试使用四个并行请求、16,384 的上下文长度和零温度；在 980 道 MMLU-Pro 题目上，35B 四位量化模型得分为 64.90，125B 模型的三位和四位量化版本分别为 68.37 和 70.71。批处理值得在能等待结果的任务中考虑，但选型仍要同时看质量、耗时和机器的内存与存储条件；这些结果是作者报告，并非本站实测。</p>

<p lang="en">The author published scripts, question lists and the configuration: the machine has 32 GB of RAM and uses llama.cpp, with models larger than RAM memory-mapped and their weights read from an NVMe drive. The second run used four parallel requests, a 16,384-token context and temperature zero. On 980 MMLU-Pro questions, the 4-bit 35B model scored 64.90, while the 3-bit and 4-bit versions of the 125B model scored 68.37 and 70.71 respectively. Batch processing is worth considering when a task can wait, but model choice still depends on quality, time, memory and storage. These are the author's reported results; we did not run the tests.</p>
