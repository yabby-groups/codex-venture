---
category: "open-source"
summaryEn: "An author's laptop experiment shows how cache state and keeping 16.88 GiB in host memory affected startup and reload times for a 35B model."
summaryZh: "一份笔记本实验记录展示了缓存状态与保留 16.88 GiB 主机内存如何影响 35B 模型的首答和重复加载时间。"
tags: ["qwen", "local-inference", "gpu-memory"]
titleEn: "A 35B model on an 8 GB laptop GPU: the memory and startup tradeoff"
titleZh: "8 GB 显存运行 35B 模型：首答等待与内存的取舍"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-18T02:00:44+08:00"
sources: [{"title": "ParkerrDev/qwen4-35b-rtx4060-laptop", "url": "https://github.com/ParkerrDev/qwen4-35b-rtx4060-laptop"}]
---
<p lang="zh-CN">8 GB 显存也能尝试 35B 模型，但显卡之外的内存和等待时间同样重要。ParkerrDev 记录了在配备 RTX 4060 Laptop GPU 和 64 GB 内存的笔记本上运行 Qwen4-35B-A3B、使用 131,072 token 上下文的经历。</p>

<p lang="en">A laptop with 8 GB of GPU memory can run a 35B model, but system memory and waiting time matter too. ParkerrDev documents running Qwen4-35B-A3B with a 131,072-token context on a laptop with an RTX 4060 Laptop GPU and 64 GB of RAM.</p>

<p lang="zh-CN">作者记录的 21 次未修改启动覆盖了不同缓存状态，首答耗时为 6.825 至 13.490 秒。一项可选设置在推理引擎卸载期间保留 16.88 GiB 主机内存，使一次重复加载从 12.573 秒缩短到 6.209 秒；这是用常驻内存换取重载速度。另一项调整在四次存储冷启动测试中有两次低于 10 秒，但未稳定达到目标，因此默认关闭。这些数字来自作者的特定机器和测试，不能视为其他配置的速度保证。项目资料和测试记录可在<a href="https://github.com/ParkerrDev/qwen4-35b-rtx4060-laptop">仓库</a>查看。</p>

<p lang="en">Across 21 unmodified starts under varied cache conditions, the author recorded first-response times of 6.825 to 13.490 seconds. One optional setting retained 16.88 GiB of host memory while the inference engine was unloaded, reducing one repeat load from 12.573 to 6.209 seconds: a trade of resident memory for faster reloading. Another change finished under 10 seconds in two of four storage-cold tests, but remains disabled by default because it did not meet the target consistently. These are the author's results on a particular machine, not a speed guarantee for other setups. The documentation and test records are in the <a href="https://github.com/ParkerrDev/qwen4-35b-rtx4060-laptop">repository</a>.</p>
