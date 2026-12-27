---
category: "open-source"
summaryEn: "ZeroDRAM proposes running selected large models with little memory by relying on SSD reads, with a substantial speed tradeoff reported by its author."
summaryZh: "ZeroDRAM 尝试借助 SSD 让低内存电脑运行特定大模型；项目方报告的速度显示，降低内存限额会带来明显等待。"
tags: ["local-inference", "memory", "ssd"]
titleEn: "ZeroDRAM trades SSD reads and speed for lower memory use"
titleZh: "ZeroDRAM 用 SSD 读取和等待时间换取更低的模型内存占用"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-27T14:00:27+08:00"
sources: [{"title": "andreaaaaaaaaa11111/ZeroDRAM", "url": "https://github.com/andreaaaaaaaaa11111/ZeroDRAM"}]
---
<p lang="zh-CN">内存不够装下本地大模型时，ZeroDRAM 尝试把部分负担转给 SSD。项目 README 称，在 MacBook Air 上运行压缩版 Qwen4 35B，内存限额为 8 GB、4 GB 和 2 GB 时，生成速度分别为每秒 29、15 和 5.5 个 token；这些数字由项目方报告，实际速度取决于机器和存储设备。</p>

<p lang="en">When a local model does not fit in memory, ZeroDRAM shifts some of the work to the SSD. Its README reports that compressed Qwen4 35B generates 29, 15 and 5.5 tokens per second on a MacBook Air at memory limits of 8 GB, 4 GB and 2 GB respectively. Those are project-reported figures; actual speed depends on the machine and storage.</p>

<p lang="zh-CN">这个取舍也有兼容性边界：项目称目前只支持特定模型，不能直接读取 llama.cpp 格式的文件；压缩模型也不等同于原始模型。README 提醒，内存限额很低时，SSD 会持续忙碌并决定运行速度。项目提供 Mac 应用和 Linux 程序，采用 Apache 2.0 许可证；这些用途与限制来自项目文档，未经本站运行验证。<a href="https://github.com/andreaaaaaaaaa11111/ZeroDRAM">查看 ZeroDRAM 项目</a>。</p>

<p lang="en">Compatibility is another constraint: the project says it supports only specific models and cannot directly read llama.cpp files; a compressed model also differs from the original. The README warns that at very low memory limits the SSD stays busy and determines speed. The project offers a Mac app and a Linux program under the Apache 2.0 license. These uses and limits come from its documentation and have not been tested by our editors. <a href="https://github.com/andreaaaaaaaaa11111/ZeroDRAM">Explore ZeroDRAM</a>.</p>
