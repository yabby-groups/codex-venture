---
category: "open-source"
summaryEn: "The mj-mlx maintainer ran Qwen3.6-35B with 20.4 GB of weights on a 16 GB M4 MacBook Pro. The beta requires a source build and exposes a Python API."
summaryZh: "mj-mlx 维护者在 16 GB 的 M4 MacBook Pro 上跑起了权重占 20.4 GB 的 Qwen3.6-35B。测试版需从源码构建，通过 Python API 接入。"
tags: ["mlx", "apple-silicon", "moe"]
titleEn: "mj-mlx streams expert weights from SSD to run a 35B model on a 16 GB Mac"
titleZh: "mj-mlx 从 SSD 按需读取专家权重，让 16 GB Mac 跑起 35B 模型"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-30T06:46:43+08:00"
sources: [{"title": "adityakm24/mj-mlx", "url": "https://github.com/adityakm24/mj-mlx"}]
---
<p lang="zh-CN">mj-mlx 的维护者在一台 16 GB 的 M4 MacBook Pro 上跑起了权重占 20.4 GB 的 Qwen3.6-35B。这个基于 MLX 的引擎按需从 SSD 读取混合专家模型的专家权重，因此无需让所有专家同时常驻内存。</p>

<p lang="en">The maintainer of mj-mlx ran Qwen3.6-35B, with 20.4 GB of weights, on a 16 GB M4 MacBook Pro. The MLX-based engine streams expert weights from the SSD as needed, so it can run a mixture-of-experts model without keeping every expert in memory at once.</p>

<p lang="zh-CN">维护者在同一台机器上交替运行两款引擎，报告 mj-mlx 的持续生成速度为每秒 22.6 个 token，llama.cpp 为 4.2 个。处理 512 token 的提示词时，两者分别为每秒 171 和 16 个 token。前一组看回答开始后生成得有多快，后一组看输入处理速度。首次加载和等到第一个 token 的总时间还要单独看。这些数字来自维护者的单机测试。</p>

<p lang="en">The maintainer alternated between the two engines on the same Mac and reported generation rates of 22.6 tokens per second for mj-mlx and 4.2 for llama.cpp. On a 512-token prompt, the engines processed 171 and 16 tokens per second, respectively. The first pair measures how fast the answer comes out once generation starts. The second measures prompt processing. Initial load time and the total wait for the first token are separate measurements. The figures come from the maintainer’s tests on one machine.</p>

<p lang="zh-CN">0.1.0.dev0 测试版需要从源码构建，已测试的环境使用 Python 3.11 和 MLX 0.32.x。当前接入方式限于项目自己的 Python API，适合先在本地脚本里试。<a href="https://github.com/adityakm24/mj-mlx">项目仓库与测试记录</a></p>

<p lang="en">The 0.1.0.dev0 beta requires a source build. The tested setup uses Python 3.11 and MLX 0.32.x. The engine is available through its own Python API, making a local script the entry point for trying it. <a href="https://github.com/adityakm24/mj-mlx">Project repository and benchmark records</a></p>
