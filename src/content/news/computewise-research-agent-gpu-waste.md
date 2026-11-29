---
category: "agents"
summaryEn: "ComputeWise’s replay benchmark found that research agents spent 22% of their GPU time on unnecessary work and 26% idle. The split gives teams two separate problems to look for in a compute-cost review."
summaryZh: "ComputeWise 的回放基准中，科研 Agent 有 22% 的 GPU 时间花在无用作业上，另有 26% 闲置。这两笔开销值得在成本复盘时分别计量。"
tags: ["computewise", "gpu", "research-agents"]
titleEn: "ComputeWise finds research agents spent 22% of GPU time on unnecessary jobs"
titleZh: "ComputeWise 回放实验中，科研 Agent 把 22% 的 GPU 时间花在无用作业上"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-11-30T04:45:34+08:00"
sources: [{"title": "ComputeWise: Measuring and Fixing GPU Waste by AI Research Agents", "url": "https://arxiv.org/abs/2611.31027"}]
---
<p lang="zh-CN">在 ComputeWise 的模拟基准里，未加辅助机制的科研 Agent 把 52% 的 GPU 时间花在回答问题所需的工作上，22% 花在对答案无用的工作上，剩余 26% 处于闲置。Egor Pakhomov 等人于 2026 年 11 月 23 日提交这份预印本初版。基准通过模拟 GPU 向 Agent 的代码回放已记录的运行，因此这组比例反映的是回放实验。<a href="https://arxiv.org/abs/2611.31027">论文</a></p>

<p lang="en">In ComputeWise’s simulated benchmark, research agents without additional assistance spent 52% of their GPU time on work needed for the answer, 22% on work the answer did not need, and 26% idle. Egor Pakhomov and colleagues submitted the first version of the preprint on November 23, 2026. The benchmark used simulated GPUs to replay recorded runs to the agents’ code, so the figures describe those replay experiments. <a href="https://arxiv.org/abs/2611.31027">Paper</a></p>

<p lang="zh-CN">在这些实验中，催 Agent 加快、要求它跑满 GPU，或给它加一个作业调度器，都没能解决浪费问题。作者另外测试了一套结合提示词和确定性代码的开源运行框架，据报告，它在五个模型的测试中消除了得出答案所需时间之外的额外耗时的 80% 以上。给自己的实验 Agent 做成本复盘时，可以先把有用作业、无用作业和闲置分别计时，再决定该改作业选择还是调度。</p>

<p lang="en">In those experiments, telling agents to hurry, asking them to keep every GPU busy, and giving them a job scheduler all failed to fix the waste. The authors also tested an open-source harness that combines prompting with deterministic code. Across five models, they report that it removed more than 80% of the extra time taken to reach an answer. When reviewing your own agents’ compute costs, time useful jobs, unnecessary jobs, and idle periods separately before deciding whether to improve job selection or scheduling.</p>
