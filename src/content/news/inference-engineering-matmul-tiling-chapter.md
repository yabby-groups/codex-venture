---
category: "models"
summaryEn: "Chapter 6.1 follows the same matrix operation through three GPU kernels. Use its interactive figure to trace what threads read and where shared memory lets them reuse data."
summaryZh: "直接打开课程第 6.1 章，在互动图里沿三版矩阵乘法追踪线程怎样读数据、共享内存在哪里让数据得以复用。"
tags: ["gpu", "inference-engineering", "matrix-multiplication"]
titleEn: "Follow one tile through three GPU matrix multiplication kernels"
titleZh: "跟着一块数据，看懂三版 GPU 矩阵乘法"
type: "insights"
version: "Chapter 6.1 and its RTX 3050 Laptop GPU example, reviewed 2026-12-05"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 70, "tier": "standard", "audience": "adjacent"}
published: "2026-12-06T00:02:11+08:00"
sources: [{"title": "Inference Engineering, from Scratch", "url": "https://ai-inference-engineering-from-scrat.vercel.app/"}]
---
<p lang="zh-CN"><em>Inference Engineering, from Scratch</em> 的第 6.1 章把一个矩阵乘法拆成三版。先看朴素实现，再看相邻线程怎样读取相邻地址，让 GPU 合并这些访问。最后看共享内存分块怎样把一小块数据留在线程块内，供多个线程复用。想看懂这两种优化，可以直接从这一章开始。<a href="https://ai-inference-engineering-from-scrat.vercel.app/">课程首页与第 6.1 章入口</a></p>

<p lang="en">Chapter 6.1 of <em>Inference Engineering, from Scratch</em> walks through three versions of matrix multiplication. It starts with a naive kernel, then looks at how neighboring threads can read neighboring addresses so the GPU can combine those accesses. The final version puts tiles in shared memory so threads in a block can reuse them. Start here if you want to see what those two optimizations change. <a href="https://ai-inference-engineering-from-scrat.vercel.app/">Course home and Chapter 6.1 entry point</a></p>

<p lang="zh-CN">点开分块图，挑一块输入数据，顺着三版实现看它由哪些线程读取、在哪里被再次使用。课程还提供可运行的代码。课程页面展示的朴素版在 RTX 3050 Laptop GPU 上比 cuBLAS 慢约 60 倍。这是作者在该设备上演示的差距，本站未复跑代码。</p>

<p lang="en">Open the interactive tiling figure and pick a tile of input data. Follow it through the three versions to see which threads read it and where it gets reused. The course also provides runnable code. In the course’s RTX 3050 Laptop GPU demonstration, the naive kernel was about 60 times slower than cuBLAS. That gap comes from the course’s example on that device. We did not rerun the code.</p>
