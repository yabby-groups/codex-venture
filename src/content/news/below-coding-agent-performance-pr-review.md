---
category: "coding"
summaryEn: "Of 82 performance PRs analyzed in Below, 32 ran faster, 34 showed the expected signal for the claimed mechanism, and 42 changed their output."
summaryZh: "Below 详细分析了 82 个性能 PR，32 个确实变快，34 个出现了提速机制所预期的信号，42 个改变了输出。"
tags: ["coding-agents", "code-review", "performance"]
titleEn: "The AI-written PR ran faster. Did it still do the same work?"
titleZh: "AI 写的 PR 跑得更快，做的还是同一件事吗？"
editorial: {"score": 90, "tier": "lead", "audience": "core"}
published: "2026-11-29T05:15:55+08:00"
sources: [{"title": "Below the Stopwatch: Checking the Performance Claims of Coding Agents in the Kernel", "url": "https://arxiv.org/abs/2611.31460"}]
---
<p lang="zh-CN">如果一个性能 PR 声称「文件只读一次」，计时只能告诉评审者程序有没有变快。11 月 25 日公布的 Below 预印本把这类主张对应到可以观测的内核或硬件信号，由看不到提速声明的构建 Agent 重建修改前后的代码，再用计时、硬件计数器和 LTTng 内核追踪做比较。</p>

<p lang="en">If a performance PR claims it reads a file only once, timing tells reviewers whether the program ran faster. The Below preprint, announced November 25, maps such claims to observable kernel or hardware signals. A build agent that never sees the speedup claim rebuilds the code before and after the change. The researchers then compare the builds using timings, hardware counters, and LTTng kernel traces.</p>

<p lang="zh-CN">作者从 AIDev 数据集的 1,343 个运行时性能 PR 入手。在详细分析的 82 个 PR 中，32 个变快，28 个变化不明确，22 个变慢。34 个出现了提速机制所预期的信号，42 个改变了输出。预印本摘要没有给出输出变化与提速组的交集。实际评审可以把这三个问题分别查一遍：同一输入下输出是否符合预期、耗时是否下降、声称减少的操作是否真的少了。对「文件只读一次」的改动，可以直接观测读取次数。</p>

<p lang="en">The authors started with 1,343 runtime-performance PRs from AIDev. Of the 82 they analyzed in detail, 32 ran faster, 28 showed no clear change, and 22 ran slower. The expected signal for the claimed mechanism appeared in 34 PRs, and 42 changed their output. The abstract gives no count for the overlap between output changes and speedups. In a review, check whether the same input still gives the expected output, whether runtime fell, and whether the operation cited in the PR actually happened less often. For a change that claims to read a file only once, count the reads.</p>
