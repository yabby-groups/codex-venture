---
category: "open-source"
summaryEn: "Unsloth reports faster generation with its refreshed Qwen4-35B-A3B GGUF on an RTX 5090. Separate tests of three-token drafting show how much the result can depend on prompt length."
summaryZh: "Unsloth 报告新版 Qwen4-35B-A3B GGUF 在 RTX 5090 上生成更快。另一组三 token 草拟测试显示，提示长度会影响设置带来的收益。"
tags: ["unsloth", "qwen4", "gguf", "mtp"]
titleEn: "Is Unsloth’s updated Qwen4 GGUF worth downloading again?"
titleZh: "Unsloth 的 Qwen4 GGUF 更新了，哪些单卡用户值得重下？"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-12-09T16:00:40+08:00"
sources: [{"title": "Qwen4 MTP Update", "url": "https://github.com/unslothai/unsloth/releases/tag/v0.1.931-beta"}]
---
<p lang="zh-CN">Unsloth 在 12 月 8 日发布的 v0.1.931-beta 中重新上传了带新版多 token 预测（MTP）层的 Qwen4-35B-A3B GGUF 权重。MTP 会提前草拟后续 token，再保留通过模型校验的结果。danielhanchen 在发布说明中报告，同为 UD-Q4_K_XL 量化，新旧文件在 RTX 5090 上的生成速度分别为 298.4 和 269.2 token/s。</p>

<p lang="en">Unsloth re-uploaded its Qwen4-35B-A3B GGUF weights with an updated multi-token prediction (MTP) layer in v0.1.931-beta, released December 8. MTP drafts upcoming tokens and keeps the ones the model verifies. In the release notes, danielhanchen reports 298.4 tokens per second with the updated file and 269.2 with the previous one on an RTX 5090, both at UD-Q4_K_XL quantization.</p>

<p lang="zh-CN">发布说明还单独比较了新版 GGUF 的两种草拟设置。在 RTX 5090 和 Radeon AI PRO R9700 的短提示测试中，每次草拟 3 个 token 比草拟 2 个快 3.1% 至 5.7%。换成约 16,500 token 的提示，两种设置的速度差距在 4% 以内。启用 3-token 草拟的条件是模型完整放在一张 NVIDIA GPU 上，或完整放在一张使用 ROCm 的 AMD GPU 上。</p>

<p lang="en">A separate test compared two drafting settings on the updated GGUF. With short prompts on the RTX 5090 and Radeon AI PRO R9700, drafting three tokens at a time was 3.1% to 5.7% faster than drafting two. With a roughly 16,500-token prompt, the two settings were within 4% of each other. Three-token drafting applies when the full model fits on one NVIDIA GPU or one AMD GPU running ROCm.</p>

<p lang="zh-CN">如果你的配置也是 RTX 5090 加 UD-Q4_K_XL，可以用第一组数字估算重下权重可能带来的收益。如果日常任务多是长文，则可以拿自己的长提示分别测一次新旧文件。发布方的长提示数字比较的是新版文件上的草拟设置，重下权重能快多少还得看你的任务。</p>

<p lang="en">If you also use an RTX 5090 with UD-Q4_K_XL, the first pair of figures gives you a reference for deciding whether to download the weights again. If most of your work involves long documents, try the same long prompt with each file. The publisher’s long-prompt figures compare drafting settings on the updated file, so the gain from replacing the weights depends on your workload.</p>
