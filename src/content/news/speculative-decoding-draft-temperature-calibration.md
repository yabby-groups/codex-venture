---
category: "models"
summaryEn: "In a preprint on speculative decoding, tuning the draft model’s temperature increased acceptance length by up to about 10%. The finding gives inference teams something to check when top-token agreement is already high."
summaryZh: "一篇投机解码预印本报告，只调草稿模型的温度，接受长度最高增加约 10%。即使首选词元经常一致，概率分布也值得检查。"
tags: ["speculative-decoding", "inference", "calibration"]
titleEn: "Why speculative decoding can accept short drafts even when the top token matches"
titleZh: "头号词元都猜对了，投机解码为什么还是只收一小段？"
editorial: {"score": 71, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T13:05:25+08:00"
sources: [{"title": "Draft Calibration for Speculative Decoding: Accelerating LLM Serving by Matching Draft and Target Distributions", "url": "https://arxiv.org/abs/2611.33111"}]
---
<p lang="zh-CN">草稿模型把正确的候选词元排在第一位，仍可能给它分配比目标模型更低的概率。Yuxing Liu 等人于 11 月 24 日提交的预印本在所考察的开源草稿模型中观察到了这种偏差。投机解码的接受概率与两套分布的差距有关，单看头号候选是否一致，会漏掉候选词元之间的概率分配差异。</p>

<p lang="en">A draft model can rank the right token first and still assign it less probability than the target model does. Yuxing Liu and colleagues observed this pattern in the open-source draft models they examined in a preprint submitted on November 24. Acceptance in speculative decoding depends on how far apart the distributions are. Checking whether the models agree on the top token misses differences in how they spread probability across candidates.</p>

<p lang="zh-CN">作者只调整草稿分布的温度，在测试任务中观察到接受长度最高增加约 10%。这个数字衡量的是目标模型每轮验证接受的草稿有多长。如果服务里的头号候选经常一致，接受长度却偏短，可以先对照两边的概率分布，把温度校准纳入实验，并在自己的负载下另测端到端吞吐。</p>

<p lang="en">Changing the temperature of the draft distribution alone increased acceptance length by up to about 10% in the authors’ tests. That figure measures how much of the draft the target model accepts per verification round. If your serving setup often agrees on the top token but accepts short drafts, compare the two distributions, test temperature calibration, and measure end-to-end throughput separately under your own workload.</p>
