---
category: "video"
summaryEn: "A nine-model study found that clip length and prompt wording affected different parts of a rolling-ball test. The difference gives creators two variables to check separately."
summaryZh: "一项覆盖九个图生视频模型的研究发现，片长会改变滚球的运动时机，提示词则会影响球是否到达指定位置。两项变量可以分开检查。"
tags: ["image-to-video", "physical-consistency", "evaluation"]
titleEn: "In an AI rolling-ball test, apparent gravity was 5.6–7.3 times as high in 3-second clips"
titleZh: "图生视频滚球实验中，3 秒片段的表观重力是 8 秒片段的 5.6–7.3 倍"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-29T06:16:09+08:00"
sources: [{"title": "Motion Without State: Probing Dynamical Consistency and Conditioning Bias in Video Models", "url": "https://arxiv.org/abs/2610.05135"}]
---
<p lang="zh-CN">在《Motion Without State》的滚球实验中，研究者从生成轨迹估出的表观重力，3 秒片段是 8 秒片段的 5.6–7.3 倍。作者用九个图生视频模型做受控对照，在保持物理定律和初始状态一致的条件下改变可见几何、提示词或片长，再把追踪出的轨迹与物理模拟对照。他们发现，画面中事件的持续时间随片长近似线性变化。</p>

<p lang="en">In the rolling-ball experiments in <em>Motion Without State</em>, the apparent gravity inferred from generated trajectories was 5.6–7.3 times as high in 3-second clips as in 8-second clips. The authors ran controlled comparisons across nine image-to-video models. They held the physical laws and initial state fixed, varied the visible geometry, prompt wording, or clip length, and compared tracked trajectories with physics simulations. Event duration scaled roughly linearly with clip length.</p>

<p lang="zh-CN">提示词也会改变结果。在接球盘实验中，写明接球盘后，球到达盘中的比例比从碰撞后状态继续运行的模拟高 14–76 个百分点。做科普动画或产品演示时，可以固定首帧，先用不指定终点的提示词生成一组，再分别只改片长、只改终点措辞，比较球的轨迹和碰撞时机。这些倍数和百分点来自论文的滚球设置，自己的镜头需要单独检查。<a href="https://arxiv.org/abs/2610.05135">arXiv 预印本</a></p>

<p lang="en">The wording mattered too. When the prompt named the catch tray, the share of balls reaching it was 14–76 percentage points higher than in simulations continued from the post-contact state. For a science animation or product demo, keep the first frame fixed and start with a prompt that leaves the destination unspecified. Then change clip length and destination wording one at a time and compare the paths and collision timing. The reported ratios and percentage-point differences apply to the paper’s rolling-ball setup. <a href="https://arxiv.org/abs/2610.05135">arXiv preprint</a></p>
