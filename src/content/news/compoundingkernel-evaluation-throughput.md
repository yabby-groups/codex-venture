---
category: "coding"
summaryEn: "On a GPU kernel benchmark, a warm-restart fix raised evaluation throughput 3.6-fold. Parallel coding teams can track how many correct, usable measurements they get per hour before adding agents."
summaryZh: "一次热重启修复让 GPU 内核评测速率提高到原来的 3.6 倍。准备给代码生成加并发的团队，可以先数每小时有多少候选通过检查并拿到可用计时。"
tags: ["gpu-kernels", "coding-agents", "benchmarks"]
titleEn: "CompoundingKernel sped up GPU kernel search by fixing evaluation"
titleZh: "上千个 Agent 并行写 GPU 内核，测得够快才能继续扩"
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-11-29T21:32:17+08:00"
sources: [{"title": "CompoundingKernel: Self-Improving from Zero to First", "url": "https://arxiv.org/abs/2611.19230"}]
---
<p lang="zh-CN">CompoundingKernel 同时运行了上千个写 GPU 内核的 Agent。Qian Qu 等人在 11 月 20 日修订的预印本中报告，一次热重启修复让评测速率提高到原来的 3.6 倍。并发写出更多候选内核之后，能多快拿到可靠的性能测量，决定了搜索还能扩多大。</p>

<p lang="en">CompoundingKernel ran more than a thousand agents concurrently to write GPU kernels. In a preprint revised on November 20, Qian Qu and colleagues report that a warm-restart fix raised the evaluation rate by a factor of 3.6. Once agents can generate candidates in parallel at that scale, the authors argue, the rate of reliable performance measurements limits how far the search can grow.</p>

<p lang="zh-CN">Agent 从题目的 PyTorch 定义出发，正确性由模型之外的检查程序判定。每道题都有一份档案，保存通过检查的内核及其衍生关系，供控制器选择下一轮的起点。在等墙钟时间的对照中，作者报告该控制器在 38 道题中赢了 35 道，产生的正确尝试是 UCB 式树搜索的 2.4 倍。</p>

<p lang="en">Agents start from each problem’s PyTorch definition, and checks outside the model determine correctness. A per-problem archive stores passing kernels and their lineage, so the controller can choose where to start the next round. At equal wall-clock time, the authors report that the controller beat a UCB-style tree search on 35 of 38 problems and produced 2.4 times as many correct attempts.</p>

<p lang="zh-CN">这些结果来自 NVIDIA B200 上的 SOL-ExecBench。论文报告，235 道题均有经站点验证的正确内核。给自己的并行代码实验加并发前，可以先数每小时有多少候选既通过正确性检查，又拿到了可用的计时结果。保留这些候选的衍生关系，下一轮还能从已经验证过的实现继续搜索。</p>

<p lang="en">The results come from SOL-ExecBench on NVIDIA B200 GPUs. The paper reports a site-verified correct kernel for each of the 235 problems. Before adding concurrency to a parallel coding experiment, count how many candidates per hour both pass correctness checks and return usable timings. Keeping their lineage gives the next round verified implementations to build on.</p>
