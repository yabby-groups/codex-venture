---
category: "open-source"
summaryEn: "SGLang’s Paged Experts setup pairs a single consumer GPU with 62 GB of system RAM, giving workstation owners two memory figures to check before attempting deployment."
summaryZh: "SGLang 1.0 公布的 Paged Experts 配置还用了 62 GB 系统内存。准备在工作站上尝试部署时，可以先核对这两项容量。"
tags: ["sglang", "deepseek-v4-flash", "local-inference", "paged-experts"]
titleEn: "SGLang’s 16 GB GPU setup for DeepSeek-V4-Flash also uses 62 GB of RAM"
titleZh: "SGLang 用 16 GB 显卡跑 DeepSeek-V4-Flash，配置里还有 62 GB 系统内存"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-05T10:00:23+08:00"
sources: [{"title": "v1.0.0", "url": "https://github.com/sgl-project/sglang/releases/tag/v1.0.0"}]
---
<p lang="zh-CN">手上有一张 16 GB 显卡，想试 DeepSeek-V4-Flash，还得看看主机内存。SGLang 在 12 月 4 日（UTC）发布的 1.0 版本说明中列出了一套通过 Paged Experts 运行该模型的配置，使用一张 16 GB 消费级显卡和 62 GB 系统内存。</p>

<p lang="en">If you’re eyeing DeepSeek-V4-Flash for a 16 GB graphics card, check your system RAM too. In the SGLang 1.0 release notes, published December 4 UTC, the project lists a Paged Experts setup that runs the model with one 16 GB consumer GPU and 62 GB of system RAM.</p>

<p lang="zh-CN">评估手头的机器时，可以分别对照显存和系统内存两项。如果两项都符合，再查具体部署条件。发布说明中的这条配置给出了容量参考，实际速度仍需看对应配置的测试。<a href="https://github.com/sgl-project/sglang/releases/tag/v1.0.0">SGLang 1.0 发布说明</a></p>

<p lang="en">Use both memory figures to decide whether to look up the deployment requirements for your machine. The published setup gives you a capacity reference. For speed, look for measurements from that specific configuration. <a href="https://github.com/sgl-project/sglang/releases/tag/v1.0.0">SGLang 1.0 release notes</a></p>
