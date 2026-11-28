---
category: "models"
summaryEn: "Correcting activation rounding helped a W4A4 Llama-3-8B score higher on GSM8K and MMLU. The prefill and peak-memory figures come from separate implementations."
summaryZh: "补偿激活舍入误差后，W4A4 Llama-3-8B 在 GSM8K 和 MMLU 上得分更高。Prefill 耗时和峰值内存数据来自不同实现。"
tags: ["quantization", "llama", "inference"]
titleEn: "A rounding correction lifts 4-bit Llama-3-8B from 23.96% to 36.16% on GSM8K"
titleZh: "修正舍入误差后，W4A4 Llama-3-8B 的 GSM8K 准确率升至 36.16%"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T04:02:12+08:00"
sources: [{"title": "ResCom: Activation Residual Compensation for Large Language Model Quantization", "url": "https://arxiv.org/abs/2610.35955"}]
---
<p lang="zh-CN">当权重和激活都量化到 4 bit 时，落在同一个量化区间里的不同激活值会被舍入成相同的值。ResCom 预印本 v2 的作者利用舍入残差做低秩修正，以补偿层输出误差。对 W4A4 的 Llama-3-8B，秩为 32 的注意力修正把五样本 GSM8K 准确率从 23.96% 提高到 36.16%，MMLU 也提高了 2.89 个百分点。</p>

<p lang="en">With both weights and activations quantized to 4 bits, different activation values in the same quantization bin round to the same value. In v2 of the ResCom preprint, the authors use the rounding residual to compute a low-rank correction for layer-output error. On W4A4 Llama-3-8B, a rank-32 attention correction raised five-shot GSM8K accuracy from 23.96% to 36.16% and improved MMLU by 2.89 percentage points.</p>

<p lang="zh-CN">作者在 FP32 修正实现上测得 4K prefill 耗时增加 2.25%。另一套紧凑存储实现的峰值内存比 FP16 低 27.7%。部署时如果要判断修正值不值得用，先确认评测中的「4-bit」是否包括激活，再核对准确率、prefill 耗时和峰值内存是否来自同一套实现。</p>

<p lang="en">The authors measured a 2.25% increase in 4K prefill time with the FP32 correction implementation. A separate compact-storage implementation used 27.7% less peak memory than FP16. To evaluate the correction for deployment, first check whether a “4-bit” result covers activations, then check whether accuracy, prefill time, and peak memory were measured on the same implementation.</p>
