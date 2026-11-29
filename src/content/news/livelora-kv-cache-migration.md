---
category: "models"
summaryEn: "On 32 active 8K-token sessions, the authors report about 69-fold faster adapter rollout than full-history recomputation, with about 4.8% decoding overhead and constraints on which model components can change."
summaryZh: "在 32 个各含 8K token 的活跃会话上，作者报告 LiveLoRA 的适配器发布速度约为全量重算的 69 倍，代价是约 4.8% 的解码开销和对更新范围的限制。"
tags: ["lora", "kv-cache", "inference-serving"]
titleEn: "LiveLoRA speeds up adapter swaps at a cost to everyday decoding"
titleZh: "LiveLoRA 加快长会话热换适配器，日常解码多花约 4.8%"
editorial: {"score": 79, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T21:32:17+08:00"
sources: [{"title": "LiveLoRA: Exact KV Cache Migration Across LoRA Updates for LLM Agents", "url": "https://arxiv.org/abs/2611.31105"}]
---
<p lang="zh-CN">给正在运行的长会话换 LoRA，按新适配器重算全量历史会拖慢发布。Tianyi Huang 等人在 11 月 23 日提交的 LiveLoRA 预印本中报告，在 Qwen2.5-3B-Instruct 的 32 个活跃会话上，每个会话有 8K token，迁移 KV 缓存让适配器发布速度达到全量重算的约 69 倍。在作者的服务测试中，解码开销比原生缓存解码高约 4.8%。</p>

<p lang="en">Recomputing the full history of active sessions under a new LoRA adapter can slow a rollout. In the LiveLoRA preprint submitted November 23, Tianyi Huang and colleagues report that KV cache migration made adapter rollout about 69 times as fast as full-history recomputation on Qwen2.5-3B-Instruct, with 32 active sessions of 8K tokens each. Their serving benchmarks measured about 4.8% decoding overhead relative to native cached decoding.</p>

<p lang="zh-CN">LiveLoRA 冻结较低的解码器块，并固定 K/V 适配器的降维投影。运行时据此重建最后一块的 K/V 缓存，用新适配器重新计算最后一个 token 对应的下一 token logits，再一起切换适配器、缓存和 logits。作者在这些结构约束和精确算术下证明，续写与全量重算等价。</p>

<p lang="en">LiveLoRA freezes the lower decoder blocks and fixes the K/V adapter down-projections. The runtime can then reconstruct the final block’s K/V cache, re-evaluate the latest token with the new adapter, and commit the adapter, cache, and next-token logits together. The authors prove equivalence to full-history recomputation under these architectural constraints and exact arithmetic.</p>

<p lang="zh-CN">评审长会话热更新方案时，可以把活跃会话数、历史长度和更新频率放进同一笔账，再比较发布时重算历史的成本与两次发布之间累积的解码开销。适配器允许改动哪些层和投影，决定了这套迁移方法能否用于该服务。</p>

<p lang="en">For a long-session serving workload, use active session count, history length, and update frequency to compare rollout-time recomputation with the decoding overhead accumulated between updates. Which layers and projections an adapter is allowed to change determines whether this migration method fits the service.</p>
