---
category: "models"
summaryEn: "An MLX study found better next-token prediction at the same storage budget, while a representative mixed-precision configuration scored seven fewer correct answers than uniform 4-bit on an ARC-Challenge subset."
summaryZh: "一项 MLX 实验在相同存储预算下改善了下一 token 预测，但代表性混合位宽方案在 ARC-Challenge 子集上比统一 4 位少答对 7 题。"
tags: ["mlx", "quantization", "qwen3", "evaluation"]
titleEn: "At the same storage budget, mixed precision improved token prediction but scored lower on ARC"
titleZh: "存储预算相同，混合位宽改善了 token 预测，却在 ARC 子集少答对 7 题"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-11-30T14:32:35+08:00"
sources: [{"title": "Selection Policies for Equal-Byte Mixed-Precision Quantization of Small Language Models", "url": "https://arxiv.org/abs/2611.28318"}]
---
<p lang="zh-CN">在相同的参数存储预算下，Qwen3-1.7B 的一个混合位宽方案改善了下一 token 预测，却在 400 道 ARC-Challenge 题中答对 156 道，统一 4 位方案答对 163 道。这是 Smit Anand 于 11 月 20 日提交的预印本中，一个代表性混合方案在该题集子集上的结果。<a href="https://arxiv.org/abs/2611.28318">预印本</a></p>

<p lang="en">At the same parameter storage budget, one mixed-precision configuration for Qwen3-1.7B improved next-token prediction but answered 156 of 400 ARC-Challenge questions correctly, compared with 163 for uniform 4-bit. That was the result for one representative configuration on the subset reported in Smit Anand’s November 20 preprint. <a href="https://arxiv.org/abs/2611.28318">Preprint</a></p>

<p lang="zh-CN">实验用同一个 MLX 仿射量化器给不同矩阵分配 2、4 或 8 位。主实验中，每次搜索评估 500 种不同的分配。与统一 4 位相比，采用二元锦标赛选择的遗传搜索在 10 个配对随机种子上都降低了 AG News 和 IMDb 留出数据的下一 token 负对数似然，平均分别降低 0.0616 和 0.0152。用 MLX 复做选型对照时，可以固定参数存储预算、保留统一 4 位基线，并记录搜索评估了多少种方案，再用应用实际要做的任务决定是否更换。</p>

<p lang="en">The experiment used the same MLX affine quantizer to assign 2, 4, or 8 bits to different matrices. Each search run in the main study evaluated 500 distinct allocations. Compared with uniform 4-bit, genetic search with binary tournament selection lowered held-out next-token negative log-likelihood on both AG News and IMDb across all 10 paired seeds, with average reductions of 0.0616 and 0.0152, respectively. For an MLX comparison of your own, hold parameter storage fixed, keep the uniform 4-bit baseline, and record how many allocations the search evaluates. Use the tasks your application actually performs to decide whether to switch.</p>
