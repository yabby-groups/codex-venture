---
category: "open-source"
summaryEn: "ZeroDRAM documents a low-memory approach to local models, alongside substantial SSD activity and limited model-format support."
summaryZh: "ZeroDRAM 展示低内存运行本地模型的思路，也列出了频繁读取 SSD 和模型格式支持有限的代价。"
tags: ["local-models", "inference", "ssd"]
titleEn: "ZeroDRAM trades SSD reads for lower model memory limits"
titleZh: "内存放不下模型，ZeroDRAM 把一部分代价交给 SSD"
type: "open-source"
version: "README verified 2027-01-01"
verified: "2027-01-01"
status: "current"
tested: false
project: "cda6784c02ce026aa81a944f0f9c5810db69cde1950d558b83a292e1554daba4"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2027-01-01T14:00:26+08:00"
sources: [{"title": "zerodram/zerodram", "url": "https://github.com/zerodram/zerodram"}]
---
<p lang="zh-CN"><a href="https://github.com/zerodram/zerodram">ZeroDRAM</a> 想让个人电脑运行内存放不下的模型，但代价落在速度和磁盘读取上。项目 README 报告，在一台 MacBook Air 上运行 Qwen4 35B 时，程序内存上限设为 4 GB 的速度为每秒 17 个 token；降到 2 GB 时为每秒 5.5 个。这是项目方报告的数据，不能视为独立测试或其他机器的预期速度。</p>

<p lang="en"><a href="https://github.com/zerodram/zerodram">ZeroDRAM</a> aims to run models larger than a personal computer’s available memory, trading speed and disk activity for a lower memory limit. Its README reports 17 tokens per second for Qwen4 35B on a MacBook Air with a 4 GB program limit, falling to 5.5 tokens per second at 2 GB. These are project-reported figures, not independent test results or expected speeds on other machines.</p>

<p lang="zh-CN">项目称 2 GB 配置下每生成一个 token 约读取 400 MB，因此 SSD 速度很关键。README 列出 Mac、Windows 和 Linux 版本，也说明模型格式支持有限：除项目自己的文件外，仅列出 gpt-oss 和 Qwen3 的 GGUF 文件。这篇介绍基于项目文档，尚未运行验证。</p>

<p lang="en">The project says the 2 GB configuration reads roughly 400 MB per generated token, making SSD speed consequential. Its README lists Mac, Windows and Linux versions and describes limited model-format support: beyond its own files, it lists GGUF files for gpt-oss and Qwen3. This account is based on the documentation; we have not run the software.</p>
