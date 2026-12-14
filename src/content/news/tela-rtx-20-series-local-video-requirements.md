---
category: "open-source"
summaryEn: "A Turing port of Tela targets older NVIDIA cards, but its documentation makes system RAM, storage speed and licensing part of the decision."
summaryZh: "一个 Tela 的 Turing 移植版瞄准旧款 NVIDIA 显卡；项目文档显示，系统内存、存储速度和许可同样影响是否适合使用。"
tags: ["tela", "minimax-h3", "nvidia"]
titleEn: "An RTX 20-series Tela port puts system RAM and storage in the picture"
titleZh: "旧款 RTX 20 系显卡尝试本地视频生成，还要看内存和硬盘"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-14T14:00:20+08:00"
sources: [{"title": "wawo-123/tela-rtx20xx-sm75", "url": "https://github.com/wawo-123/tela-rtx20xx-sm75"}]
---
<p lang="zh-CN">手里有 RTX 2060 等旧显卡的用户，可以关注 <a href="https://github.com/wawo-123/tela-rtx20xx-sm75">tela-rtx20xx-sm75</a>：项目作者称，这个 Tela 的 Turing 架构移植版可以在本地运行 MiniMax-H3，生成图像以及带立体声音频的视频，并提供 Windows 预编译包。</p>

<p lang="en">Owners of older cards such as the RTX 2060 can look at <a href="https://github.com/wawo-123/tela-rtx20xx-sm75">tela-rtx20xx-sm75</a>. Its author describes it as a Turing port of Tela that runs MiniMax-H3 locally for image and video generation with stereo audio, and provides a prebuilt Windows package.</p>

<p lang="zh-CN">显存并非唯一门槛。README 称 8GB 系统内存不足，而使用 32GB 内存时，未缓存的新提示词编码速度会受存储设备影响。Turing 没有硬件 FP8 支持，项目因此使用 INT4 权重与 INT8 激活；Windows 包还需要支持 CUDA 12.x 的 NVIDIA 驱动和 CUDA 12.x 运行时。这些兼容性与性能说明来自项目文档，尚未经本站运行验证。项目附带的 Business Source License 1.1 对生产使用设有条件，使用前应阅读完整许可。</p>

<p lang="en">GPU memory is only part of the requirement. The README says 8 GB of system RAM is insufficient, while encoding an uncached new prompt on a 32 GB system depends on storage speed. Turing lacks hardware FP8 support, so the project uses INT4 weights and INT8 activations; the Windows package also requires an NVIDIA driver supporting CUDA 12.x and the CUDA 12.x runtime. These compatibility and performance claims come from the project documentation and have not been tested by this publication. The included Business Source License 1.1 places conditions on production use, so users should read the full license first.</p>
