---
category: "models"
summaryEn: "groxaxo’s GGUF follows Unsloth’s per-tensor precision layout for a local build of Qwen3.8-27B with the pi adapter. The publisher reports single-GPU smoke tests for loading, tool calls, and native MTP, with accuracy and token-use benchmarks still underway."
summaryZh: "groxaxo 为带 pi 适配器的 Qwen3.8-27B 提供了采用 Unsloth 逐张量精度布局的本地 GGUF。发布者报告已在单卡上跑通加载、工具调用和原生 MTP，准确率与 token 用量的基准测试仍在进行。"
tags: ["qwen", "gguf", "llama-cpp", "quantization", "mtp"]
titleEn: "A Qwen3.8-27B pi GGUF follows Unsloth’s precision layout"
titleZh: "带 pi 适配器的 Qwen3.8-27B 有了沿用 Unsloth 精度布局的 GGUF"
editorial: {"score": 62, "tier": "standard", "audience": "core"}
published: "2026-11-29T14:46:28+08:00"
sources: [{"title": "groxaxo/Qwen3.8-27B-pi-adapted-Unsloth-layout-GGUF", "url": "https://huggingface.co/groxaxo/Qwen3.8-27B-pi-adapted-Unsloth-layout-GGUF"}]
---
<p lang="zh-CN">如果你想用 llama.cpp 在单卡上试跑带 pi 适配器的 Qwen3.8-27B，可以从 groxaxo 独立发布的这份 GGUF 入手。发布者报告已在单卡冒烟测试中跑通模型加载、工具调用链路和原生 MTP 推测解码，这三项也可以作为在自己环境里的第一轮检查。准确率和 token 用量仍待完整基准测试。</p>

<p lang="en">If you want to try Qwen3.8-27B with the pi adapter in llama.cpp on a single GPU, groxaxo’s independently released GGUF gives you a build to try. The publisher reports that model loading, the tool-call path, and native MTP speculative decoding all worked in single-GPU smoke tests. Those are the first three things to check in your own setup. Full benchmarks for accuracy and token use are still underway.</p>

<p lang="zh-CN">按 groxaxo 的模型卡，这份量化文件沿用了固定版本的 Unsloth UD-Q4_K_XL 参考文件中的张量名称、维度和逐张量精度分配，并使用了 Unsloth 公开的重要性矩阵。<a href="https://huggingface.co/groxaxo/Qwen3.8-27B-pi-adapted-Unsloth-layout-GGUF">发布者模型卡与下载</a></p>

<p lang="en">According to groxaxo’s model card, the quantized file matches the tensor names, dimensions, and per-tensor precision assignments of a pinned Unsloth UD-Q4_K_XL reference and uses Unsloth’s public importance matrix. <a href="https://huggingface.co/groxaxo/Qwen3.8-27B-pi-adapted-Unsloth-layout-GGUF">Publisher’s model card and download</a></p>
