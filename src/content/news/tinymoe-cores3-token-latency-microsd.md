---
category: "coding"
summaryEn: "Justin Mclean’s CoreS3 measurements show how to break down the time per token by card waits, cache hits, and work that uses weights already on the board."
summaryZh: "借 Justin Mclean 的 CoreS3 记录给单个 token 的耗时分账，先看缓存挡住了几次读卡，再看等权重和执行模型各花了多少时间。"
tags: ["esp32", "tinymoe", "embedded-inference", "profiling"]
titleEn: "On the CoreS3, TinyMoE spent nearly half its time per token waiting on microSD"
titleZh: "TinyMoE 在 CoreS3 上生成一个 token，近一半时间在等读卡"
type: "workflows"
version: "100M-parameter TinyMoE on M5Stack CoreS3, as reported on 2026-12-11"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-11T16:03:56+08:00"
sources: [{"title": "Testing other model designs to speed up TinyMoE on an ESP32", "url": "https://dev.to/justinmclean/testing-other-model-designs-to-speed-up-tinymoe-on-an-esp32-14f7"}]
---
<p lang="zh-CN">TinyMoE 在 M5Stack CoreS3 上生成一个 token 要约两秒，其中近一半时间在等五六个专家网络的权重从 microSD 卡读进来。这是 Justin Mclean 在 2026 年 12 月 11 日发表的记录。按他的分析，板子通过与屏幕共用的 SPI 串行总线读卡，这条连接限制了读卡速度。其余时间大多花在从闪存或 PSRAM 读权重并执行模型计算。</p>

<p lang="en">TinyMoE took about two seconds to generate a token on the M5Stack CoreS3, and nearly half that time went to waiting for the weights of five or six experts to come off the microSD card. Justin Mclean reported those timings on December 11, 2026. He attributed the card-read ceiling to the board’s SPI serial bus, which it shares with the display. Most of the remaining time went to reading weights from flash or PSRAM and running the model’s math.</p>

<p lang="zh-CN">这个 1 亿参数的模型有 10 层，每层有 8 个专家，也就是供路由器选择的小型前馈网络。每生成一个 token，路由器在每层选两个专家。CoreS3 的 16 MB 闪存保存每个 token 都会用到的部分，8 MB PSRAM 缓存近期用过的专家。选中的专家如果没在缓存里，就要从 microSD 卡读入。把选中的专家数和实际读卡的专家数分开记，才能看出缓存省掉了多少次读卡。</p>

<p lang="en">The 100-million-parameter model has 10 layers with eight experts each. These are small feed-forward networks, and a router selects two per layer for each token. The CoreS3 keeps the parts every token needs in its 16 MB of flash and caches recently used experts in its 8 MB of PSRAM. When a selected expert is missing from that cache, the board reads it from microSD. Count expert selections and card fetches separately to see how many fetches the cache saves.</p>

<p lang="zh-CN">给自己的设备分账时，可以同时记录整枚 token 的耗时、等外部存储读完的时间，以及选中专家时缓存命中或需要读卡的次数。剩下的时间还包含从闪存或 PSRAM 读权重，解读时别全算成算术开销。McLean 在模拟器里探索了投机解码，也就是先用便宜的草稿预测多个 token，再由完整模型批量核对。他还训练了五种小模型设计并让它们在板上运行。据他报告，这一轮尝试均未让 TinyMoE 在 CoreS3 上提速。这里引用的是作者报告的结果，耗时适用于他的板卡和存储配置。<a href="https://dev.to/justinmclean/testing-other-model-designs-to-speed-up-tinymoe-on-an-esp32-14f7">原文</a></p>

<p lang="en">To profile your own device, record total time per token, time spent waiting on external storage, and how often selected experts hit the cache or require a card read. The remaining time still includes weight reads from flash or PSRAM, so keep those reads in mind when estimating the cost of the math. McLean explored speculative decoding in a simulator, using a cheap draft to predict several tokens for the full model to check together. He also trained five small model designs and ran them on the board. He reported that none of these attempts sped up TinyMoE on the CoreS3. The timings come from his write-up and apply to his board and storage setup. <a href="https://dev.to/justinmclean/testing-other-model-designs-to-speed-up-tinymoe-on-an-esp32-14f7">Original post</a></p>
