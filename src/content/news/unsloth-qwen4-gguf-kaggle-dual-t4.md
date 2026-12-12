---
category: "open-source"
summaryEn: "Unsloth reports that its latest beta gets one Qwen4-35B-A3B GGUF build past the loading crash on Kaggle’s dual T4 setup when automatic layer offloading is enabled."
summaryZh: "Unsloth 报告，最新版 beta 开启自动层卸载后，指定的 Qwen4-35B-A3B GGUF 量化版本能在 Kaggle 双 T4 上完成加载并开始微调。"
tags: ["unsloth", "qwen4", "gguf", "kaggle", "fine-tuning"]
titleEn: "Unsloth beta gets Qwen4 35B GGUF training started on Kaggle’s dual T4s"
titleZh: "Unsloth 测试版让 Qwen4 35B GGUF 在 Kaggle 双 T4 上开始微调"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-12T12:01:01+08:00"
sources: [{"title": "Qwen4 GGUF training + Monitor", "url": "https://github.com/unslothai/unsloth/releases/tag/v0.1.933-beta"}]
---
<p lang="zh-CN">Unsloth 的 12 月 11 日发布说明称，<code>Qwen4-35B-A3B</code> 的 <code>UD-Q4_K_XL</code> GGUF 量化版本，现在能在 Kaggle 的两张 T4 上开始微调。同一配置此前会在加载模型时崩溃。想按发布说明重试，需核对 Unsloth 版本为 <code>v0.1.933-beta</code>，使用对应的量化版本，并将 <code>offload_layers</code> 设为 <code>"auto"</code>，让 Unsloth 自动决定哪些模型层需要卸载。<a href="https://github.com/unslothai/unsloth/releases/tag/v0.1.933-beta">发布说明</a></p>

<p lang="en">Unsloth’s December 11 release notes report that the <code>UD-Q4_K_XL</code> GGUF quantization of <code>Qwen4-35B-A3B</code> can now start fine-tuning on Kaggle’s two T4 GPUs. The setup previously crashed while loading the model. To try the reported configuration, use Unsloth <code>v0.1.933-beta</code>, select that exact quantization, and set <code>offload_layers</code> to <code>"auto"</code> so Unsloth decides which model layers to offload. <a href="https://github.com/unslothai/unsloth/releases/tag/v0.1.933-beta">Release notes</a></p>

<p lang="zh-CN">项目方还报告了另一组硬件上的结果。在 22 GB 显存的 GPU 上，原先需要从系统内存流式读取的部分模型层可以留在空余显存中，同一模型的每步训练时间从 12.6 秒降至 8.8 秒。双 T4 记录确认的是能加载并开始训练，每步耗时来自这组 22 GB 显卡测试。</p>

<p lang="en">The project also reports a result on a separate setup with a 22 GB GPU. Spare VRAM can hold some layers that were previously streamed from system memory, bringing training time for the same model down from 12.6 to 8.8 seconds per step. The dual-T4 report covers loading the model and starting training. The step timings come from the 22 GB setup.</p>
