---
category: "open-source"
summaryEn: "StrataMoE’s documented approach uses NVMe storage to make larger sparse models accessible on low-memory laptops, with a substantial disk-space tradeoff."
summaryZh: "StrataMoE 的文档介绍了一种借助 NVMe 存储在低内存笔记本上运行大型稀疏模型的思路，代价是占用大量磁盘空间。"
tags: ["stratamoe", "llama-cpp", "moe", "nvme"]
titleEn: "StrataMoE puts model weights on NVMe for 8 GB laptops"
titleZh: "StrataMoE 把模型权重放在 NVMe 上，让 8 GB 笔记本尝试大 MoE"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2027-01-01T22:00:15+08:00"
sources: [{"title": "asystemoffields/stratamoe", "url": "https://github.com/asystemoffields/stratamoe"}]
---
<p lang="zh-CN">只有 8 GB 内存的笔记本想尝试大型稀疏混合专家模型，可以先看看 StrataMoE：项目把模型的部分权重放在 NVMe 固态硬盘上分层读取，用磁盘空间和读取开销换取较低的内存需求。它的 README 将 v4 描述为 llama.cpp 的 CPU 后端，并配有命令行工具。</p>

<p lang="en">StrataMoE offers a way to explore large sparse mixture-of-experts models on a laptop with 8 GB of memory: it reads part of the model’s weights in tiers from an NVMe SSD, trading disk space and read overhead for lower memory requirements. The project’s README describes v4 as a CPU backend for llama.cpp, accompanied by a command-line tool.</p>

<p lang="zh-CN">项目提供预打包模型，README 中列出的示例约占 21 至 37 GB，因此内存够用不代表磁盘空间也够。作者还报告了无独显的 8 GB 笔记本运行速度，但给定资料没有完整硬件配置或可独立复核的测试记录，不能据此预测其他机器的表现。项目采用 MIT 许可证；本文依据<a href="https://github.com/asystemoffields/stratamoe">项目文档</a>介绍，未实际运行。</p>

<p lang="en">The project offers prepacked models, with examples in the README occupying roughly 21–37 GB, so fitting the memory budget does not mean fitting the storage budget. Its authors also report speeds on an 8 GB laptop without a discrete GPU, but the supplied material lacks a complete hardware configuration or independently verifiable test records; those figures cannot predict performance on another machine. The project uses the MIT license. This description is based on the <a href="https://github.com/asystemoffields/stratamoe">project documentation</a>; we did not run it.</p>
