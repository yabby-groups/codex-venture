---
category: "open-source"
summaryEn: "Unsloth’s beta documents a path from GGUF LoRA training to llama.cpp deployment for Qwen4-35B-A3B. The trained adapter loads alongside the corresponding base model."
summaryZh: "Unsloth 的 beta 版给出了 Qwen4-35B-A3B 从 GGUF 微调到 llama.cpp 部署的路径。训练得到的 LoRA 适配器可以与对应基座一起加载。"
tags: ["unsloth", "qwen4", "gguf", "lora", "llama-cpp"]
titleEn: "Unsloth brings Qwen4 GGUF LoRA training to a llama.cpp workflow"
titleZh: "Unsloth 支持用 GGUF 微调 Qwen4，LoRA 可挂回 llama.cpp"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-08T18:00:31+08:00"
sources: [{"title": "Qwen4 Optims + GGUF Training", "url": "https://github.com/unslothai/unsloth/releases/tag/v0.1.930-beta"}]
---
<p lang="zh-CN">已经用 llama.cpp 跑 Qwen4-35B-A3B GGUF 的开发者，现在可以试着用 GGUF 基座训练 LoRA，再把适配器挂回 llama.cpp。Unsloth 在 2026 年 12 月 7 日发布的 v0.1.930-beta 中加入了 Qwen4 的 GGUF 训练支持。发布说明给出了一个具体的部署组合：用 Python 路径为 Qwen4-35B-A3B 训练 LoRA，将适配器保存为 GGUF，再用 llama.cpp 把它加载到对应的 Qwen4 GGUF 基座上。<a href="https://github.com/unslothai/unsloth/releases/tag/v0.1.930-beta">Unsloth 发布说明</a></p>

<p lang="en">If you already run Qwen4-35B-A3B as a GGUF in llama.cpp, Unsloth’s December 7, 2026 beta gives you a route to train a LoRA on a GGUF base and bring the adapter back to your runtime. The v0.1.930-beta release notes document a specific deployment combination: train a LoRA for Qwen4-35B-A3B through the Python workflow, save the adapter as a GGUF, then load it in llama.cpp alongside the corresponding Qwen4 GGUF base. <a href="https://github.com/unslothai/unsloth/releases/tag/v0.1.930-beta">Unsloth release notes</a></p>

<p lang="zh-CN">部署时要准备两个文件。基座 GGUF 提供模型权重，LoRA 适配器 GGUF 保存训练得到的调整，比如让模型按固定字段输出。发布说明记录了在 NVIDIA GPU 上训练 Qwen4 GGUF LoRA 的情况。评估这条 beta 路径时，可以先对照文档中的模型和运行端组合，再用自己关心的输出格式检查适配器是否奏效。</p>

<p lang="en">Deployment uses two files. The base GGUF holds the model weights, and the LoRA adapter GGUF holds the adjustments learned during training, such as how to format responses with a fixed set of fields. The release notes describe Qwen4 GGUF LoRA training on NVIDIA GPUs. To evaluate the beta workflow, start with the documented model and runtime combination, then check whether the adapter produces the output format you need.</p>
