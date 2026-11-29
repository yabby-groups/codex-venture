---
category: "models"
summaryEn: "With Qwen3-VL-8B fixed, the LoopSeek preprint reports a 10.4 percentage-point average gain over uniform sampling across five long-video benchmarks. The comparison gives developers a way to test frame selection under a fixed budget."
summaryZh: "固定 Qwen3-VL-8B 后，LoopSeek 预印本报告在五项长视频基准上的平均准确率比均匀抽帧高 10.4 个百分点。这组对照可用于检验固定帧预算下的选帧效果。"
tags: ["video-understanding", "frame-selection", "qwen3-vl"]
titleEn: "With 32 frames per question, LoopSeek raises average accuracy from 53.5% to 63.9%"
titleZh: "长视频问答每题只看 32 帧，LoopSeek 将平均准确率从 53.5% 提到 63.9%"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-30T07:33:04+08:00"
sources: [{"title": "LoopSeek: Decoupling System One Search from System Two Answering for Long Video Understanding", "url": "https://arxiv.org/abs/2611.28635"}]
---
<p lang="zh-CN">在五项长视频问答基准中，冻结的 Qwen3-VL-8B 每题读取 32 帧。LoopSeek 作者报告，均匀抽帧的平均准确率为 53.5%，改用 LoopSeek 选帧后达到 63.9%，提升 10.4 个百分点。作者另报告，与此次测试的智能体式搜索方法相比，LoopSeek 每题少用 32% 至 80% 的 GPU 时间。</p>

<p lang="en">Across five long-video question-answering benchmarks, a frozen Qwen3-VL-8B read 32 frames per question. The LoopSeek authors report that average accuracy rose from 53.5% with uniform sampling to 63.9% with LoopSeek’s frame selection, a gain of 10.4 percentage points. In a separate comparison with the agent-based search methods tested, they report 32% to 80% less GPU time per question.</p>

<p lang="zh-CN">LoopSeek 把视频划成树状组织的时间窗口。搜索组件用概率输出决定去哪里找、保留哪些帧、是否重新搜索，答题模型读完选帧后只生成一次答案。如果你在评估自己的长视频问答系统，可以固定答题模型和帧数，对照均匀抽帧与检索选帧。遇到错题时，先查入选帧里有没有支持正确答案的画面，再决定优先改检索还是答题环节。<a href="https://arxiv.org/abs/2611.28635">LoopSeek 预印本摘要</a></p>

<p lang="en">LoopSeek organizes video windows into a tree. Its search components use probability outputs to decide where to look, which frames to keep, and whether to revise the search. The answering model reads the selected frames and generates one answer. To evaluate your own long-video QA system, hold the answering model and frame count fixed and compare uniform sampling with retrieval-based selection. For wrong answers, check whether the selected frames contain the necessary evidence before deciding which part of the system to improve. <a href="https://arxiv.org/abs/2611.28635">LoopSeek preprint abstract</a></p>
