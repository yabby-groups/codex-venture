---
category: "open-source"
summaryEn: "TRL v1.20.0 adds vLLM 0.35.x support and can skip parameters the server retains. In the maintainers’ Qwen4-35B-A3B example, keeping a 41 GB table resident cut one weight sync from 22.6 seconds to 1.75 seconds."
summaryZh: "TRL v1.20.0 支持 vLLM 0.35.x，同步时可跳过服务端已保留的参数。维护者报告，在 Qwen4-35B-A3B 上保留一张 41 GB 的表后，单次权重同步从 22.6 秒降到 1.75 秒。"
tags: ["trl", "vllm", "post-training"]
titleEn: "Keeping a 41 GB table on vLLM cut one TRL weight sync to 1.75 seconds"
titleZh: "vLLM 留住一张 41 GB 的表，TRL 单次权重同步降到 1.75 秒"
editorial: {"score": 75, "tier": "standard", "audience": "vertical"}
published: "2026-12-10T12:00:16+08:00"
sources: [{"title": "v1.20.0", "url": "https://github.com/huggingface/trl/releases/tag/v1.20.0"}]
---
<p lang="zh-CN">在 Qwen4-35B-A3B 的一次权重同步中，把 41 GB 的 n-gram 表留在 vLLM 服务端，耗时从 22.6 秒降到了 1.75 秒。这组数字来自 12 月 9 日发布的 TRL v1.20.0 说明，计时范围是单次权重同步。</p>

<p lang="en">Keeping a 41 GB n-gram table on the vLLM server cut a Qwen4-35B-A3B weight sync from 22.6 seconds to 1.75 seconds. The figures come from the December 9 release notes for TRL v1.20.0 and cover a single weight sync.</p>

<p lang="zh-CN">TRL v1.20.0 新增对 vLLM 0.35.x 的支持。训练端向采样服务同步模型时，vLLM 0.35 要求重载所需权重齐全。TRL 因此把冻结权重和持久缓冲区也纳入同步，并跳过服务端通过 <code>--sleep-preserve-parameter-names</code> 明确保留的参数。评估这项取舍时，可以把保留大表所需的显存预算，与同步频率和单次节省的时间放在一起算。<a href="https://github.com/huggingface/trl/releases/tag/v1.20.0">TRL v1.20.0 发布说明</a></p>

<p lang="en">TRL v1.20.0 adds support for vLLM 0.35.x. When the trainer syncs the model to the sampling server, vLLM 0.35 requires all weights needed for reload. TRL now includes frozen weights and persistent buffers in the sync and skips parameters the server explicitly retains through <code>--sleep-preserve-parameter-names</code>. To judge the trade-off for your pipeline, weigh the GPU memory needed to keep a large table resident against how often you sync and how much time each sync saves. <a href="https://github.com/huggingface/trl/releases/tag/v1.20.0">TRL v1.20.0 release notes</a></p>
