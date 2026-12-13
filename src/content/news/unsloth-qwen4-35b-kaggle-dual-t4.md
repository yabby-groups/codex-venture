---
category: "open-source"
summaryEn: "Unsloth’s beta fixes a loading crash for one Qwen4-35B-A3B GGUF quantization on Kaggle. The maintainer reports that fine-tuning can start on two T4s with automatic layer offloading."
summaryZh: "Unsloth 测试版修复了指定 Qwen4-35B-A3B GGUF 量化版本在 Kaggle 上的加载崩溃。维护者报告，双 T4 开启自动层卸载后可以开始微调。"
tags: ["unsloth", "qwen4", "gguf", "kaggle"]
titleEn: "Unsloth beta makes Qwen4-35B-A3B fine-tuning possible on Kaggle’s two T4s"
titleZh: "Unsloth 测试版让 Kaggle 双 T4 跑起 Qwen4-35B-A3B 微调"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-13T10:00:09+08:00"
sources: [{"title": "Qwen4 Fixes + Monitor", "url": "https://github.com/unslothai/unsloth/releases/tag/v0.1.934-beta"}]
---
<p lang="zh-CN">Unsloth 在 12 月 12 日发布的 v0.1.934-beta 中修复了一个加载崩溃。维护者 shimmyshimmer 在发布说明中写道，使用 Kaggle 的两张 T4，把 <code>offload_layers</code> 设为 <code>"auto"</code>，就能加载 Qwen4-35B-A3B 的 UD-Q4_K_XL 量化版并开始微调。此前，同一配置在加载阶段就会崩溃。</p>

<p lang="en">Unsloth’s December 12 release, v0.1.934-beta, fixes a crash during model loading. In the release notes, maintainer shimmyshimmer reports that Kaggle’s two T4 GPUs can now load and start fine-tuning the UD-Q4_K_XL quantization of Qwen4-35B-A3B with <code>offload_layers</code> set to <code>"auto"</code>. The same setup previously crashed while loading the model.</p>

<p lang="zh-CN">自动卸载由 Unsloth 决定哪些模型层留在显存、哪些放到系统内存。想在 Kaggle 上试跑，可以先对齐发布说明里的三个条件：UD-Q4_K_XL 量化版、双 T4 和自动卸载。维护者报告的结果覆盖这组配置，发布说明未给出训练完成所需的时间。</p>

<p lang="en">With automatic offloading, Unsloth decides which model layers stay in GPU memory and which go to system RAM. To try the reported setup on Kaggle, match the UD-Q4_K_XL quantization, the two T4 GPUs, and the automatic offloading setting. The maintainer’s report covers that configuration, and the release notes give no time for a full training run.</p>
