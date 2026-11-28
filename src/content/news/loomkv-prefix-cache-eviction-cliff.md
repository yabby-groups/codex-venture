---
category: "models"
summaryEn: "The LoomKV authors report that lossless BF16 KV compression cut cache size by about 29% and delivered 2.7–3.6 times the baseline goodput near LMCache’s eviction cliff in AgentX."
summaryZh: "LoomKV 作者报告，BF16 KV 缓存无损压缩后约省 29% 空间。在 AgentX 的 LMCache 淘汰拐点附近，有效吞吐达到未压缩配置的 2.7–3.6 倍。"
tags: ["kv-cache", "llm-serving", "lmcache", "vllm"]
titleEn: "LoomKV kept more prefixes in cache where LMCache ran short of space"
titleZh: "LMCache 空间吃紧时，LoomKV 让更多前缀留在缓存里"
editorial: {"score": 72, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T03:01:19+08:00"
sources: [{"title": "LoomKV: Lossless KV Cache Compression from GPU Memory to SSD for LLM Serving", "url": "https://arxiv.org/abs/2611.32954"}]
---
<p lang="zh-CN">在 AgentX 测试中，当未压缩的 LMCache 外部缓存达到容量拐点、近期使用较少的前缀缓存被淘汰时，LoomKV 的外部缓存压缩模式实现了未压缩配置 2.7–3.6 倍的有效吞吐。这项基于 LMCache 和 vLLM 的预印本研究还报告，在九个模型上，BF16 KV 缓存无损压缩后的体积约为原始值的 71%。<a href="https://arxiv.org/abs/2611.32954">LoomKV 预印本</a></p>

<p lang="en">In the AgentX benchmark, LoomKV’s external cache compression delivered 2.7–3.6 times the goodput of the uncompressed setup around the point where LMCache ran short of space and evicted least recently used prefixes. The preprint, based on LMCache and vLLM, also reports lossless compression of BF16 KV caches to about 71% of their original size across nine models. <a href="https://arxiv.org/abs/2611.32954">LoomKV preprint</a></p>

<p lang="zh-CN">压缩后的前缀在同一容量预算内能留得更久，后续请求到来时就更有机会复用它们。给多轮服务规划缓存时，可以先看负载上升过程中，淘汰增多、前缀命中率下降和首 token 延迟拉长是否同时发生。这样的负载更接近论文报告大幅吞吐收益的条件。</p>

<p lang="en">With the same capacity budget, compressed prefixes can stay in cache longer, making them more likely to be available when a later request can reuse them. When sizing a cache for multi-turn traffic, check whether rising load brings more evictions, fewer prefix hits, and longer time to first token at the same time. That pattern is closer to the conditions under which the paper reports its large goodput gains.</p>
