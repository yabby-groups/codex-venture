---
category: "models"
summaryEn: "A fine-tuned model’s accuracy barely changed when researchers swapped out its 3D map. The result suggests a concrete acceptance test for systems expected to consult maps."
summaryZh: "研究人员换掉微调模型的 3D 地图后，准确率几乎没变。这给依赖地图的空间问答系统提供了一种具体的验收办法。"
tags: ["spatial-reasoning", "benchmarks", "multimodal-models"]
titleEn: "Swapping the hospital-room map barely moved model accuracy"
titleZh: "换掉病房 3D 地图，模型准确率几乎没变"
editorial: {"score": 83, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T13:16:11+08:00"
sources: [{"title": "Clinical3D-Bench: Evaluating and Improving Spatial Intelligence of Multimodal LLMs in Hospital Environments", "url": "https://arxiv.org/abs/2611.32094"}]
---
<p lang="zh-CN">把微调模型收到的真值 3D 地图换成另一段视频的地图，答题准确率几乎没变。Yang Bai 等人在 11 月 24 日提交的 Clinical3D-Bench 预印本中报告了这一结果。在这项实验里，给模型提供地图后，仍可用置换测试检查它是否真的依赖这份输入。<a href="https://arxiv.org/abs/2611.32094">arXiv 预印本</a></p>

<p lang="en">When the researchers swapped the ground-truth 3D map given to a fine-tuned model for one from another video, its answer accuracy barely moved. Yang Bai and colleagues report that result in the Clinical3D-Bench preprint submitted on November 24. Swapping maps gave them a way to check whether the model actually relied on the map it was given. <a href="https://arxiv.org/abs/2611.32094">arXiv preprint</a></p>

<p lang="zh-CN">基准包含 373 个模拟病房布局和 3,368 道题。对做空间问答验收的团队，地图置换可以成为一项具体测试。对约定以地图为准的问题，固定视频和题目，替换一份会改变正确答案的地图，例如让标注的通道宽度跨过题目给定的阈值，再按题型检查模型是否随证据改答。论文结果来自模拟场景，真实病房的验收仍需现场数据。</p>

<p lang="en">The benchmark covers 373 simulated hospital-room layouts and 3,368 questions. Teams evaluating spatial question answering can turn the map swap into an acceptance test. For a question where the map is the designated source of truth, hold the video and question fixed and substitute a map that changes the expected answer. For example, change the marked passage width so it crosses the threshold in the question. Then check by question type whether answers follow the changed evidence. The paper’s results come from simulation, and acceptance testing in real hospital rooms still calls for on-site data.</p>
