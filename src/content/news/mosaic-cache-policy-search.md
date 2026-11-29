---
category: "coding"
summaryEn: "Removing policy crossover cost MOSAIC 21.8 percentage points of average cache hit rate on held-out workloads in one intervention study. The experiment gives LLM-driven code optimization teams a concrete search step to test."
summaryZh: "在一项干预实验中，去掉策略组合让 MOSAIC 的留出负载平均缓存命中率下降 21.8 个百分点。用模型循环优化代码的团队可以单独检验这一步。"
tags: ["cache-replacement", "code-optimization", "benchmarks"]
titleEn: "MOSAIC combines two cache policies when its search stalls"
titleZh: "缓存策略搜索卡住时，MOSAIC 让模型组合两个高分方案"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-29T13:46:03+08:00"
sources: [{"title": "MOSAIC: Memory-Organized Search with Anti-Imitation Crossover for Training-Free Microarchitecture Optimization", "url": "https://arxiv.org/abs/2611.31733"}]
---
<p lang="zh-CN">Kaushal Mhapsekar 等人在 MOSAIC 预印本中报告，移除组合两种候选策略的步骤后，CPU 缓存替换策略在留出负载上的平均命中率下降了 21.8 个百分点。采用测试中更强的模型则让同一指标提高了 0.4 个百分点。这两个数字都来自论文的干预实验，衡量的是缓存命中率。</p>

<p lang="en">In the MOSAIC preprint, Kaushal Mhapsekar and colleagues report that removing a step that combines two candidate policies lowered average cache hit rate on held-out workloads by 21.8 percentage points. Using the stronger model tested in the study raised the same metric by 0.4 points. Both figures come from the paper’s intervention study and measure cache hit rate.</p>

<p lang="zh-CN">MOSAIC 保持模型权重不变，把历轮评测的经验压缩成简短记录。搜索停滞时，它挑出两种得分高、代码嵌入差异大的策略，让模型尝试组合两者的机制。如果代码优化循环反复给出相似实现，可以先把这个组合步骤作为单独变量，用未参与搜索的负载检验收益。论文的结果来自缓存替换实验，其他优化任务需要各自的留出测试。</p>

<p lang="en">MOSAIC leaves model weights fixed and stores short lessons from previous evaluations. When progress stalls, it picks two high-scoring policies with dissimilar code embeddings and asks the model to combine their mechanisms. If a code optimization loop keeps returning similar implementations, teams can vary this combination step on its own and measure the result on workloads excluded from the search. The reported gains come from cache replacement, so other optimization tasks need their own held-out tests.</p>
