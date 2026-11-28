---
category: "agents"
summaryEn: "LatentLens holds the agent harness fixed and tests communication through internal representations. On seven Qwen3 benchmarks, the tested interface provided no accuracy gains."
summaryZh: "LatentLens 固定 Agent 编排，只改变通信接口。作者报告，在使用 Qwen3 的七项基准中，所测内部表示接口没有提高准确率。"
tags: ["latentlens", "multi-agent", "qwen3"]
titleEn: "Passing internal representations between agents can hurt accuracy"
titleZh: "多 Agent 直接交换内部表示，准确率反而可能下降"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-11-29T03:31:24+08:00"
sources: [{"title": "LatentLens: Rethinking Latent Interface in Multi-Agent Systems", "url": "https://arxiv.org/abs/2611.31582"}]
---
<p lang="zh-CN">LatentLens 的作者固定多 Agent 的编排框架，再加入直接传递模型内部表示的通信接口。预印本报告，在使用 Qwen3 模型的七项基准中，所测接口没有带来准确率提升，部分情况下还明显降低了准确率。作者发现，内部表示保留了部分领域信息，但接口中的重对齐不兼容会拖累表现，连续多次传递还可能放大误差。<a href="https://arxiv.org/abs/2611.31582">LatentLens 预印本</a></p>

<p lang="en">The LatentLens authors held the multi-agent harness fixed and added an interface that passes internal model representations between agents. Across seven benchmarks using Qwen3 models, the tested interface yielded no accuracy gains and sometimes reduced accuracy substantially. The authors found that the representations retained some domain information, while incompatible realignment hurt performance and repeated transfers could amplify errors. <a href="https://arxiv.org/abs/2611.31582">LatentLens preprint</a></p>

<p lang="zh-CN">如果团队在评估这类接口，可以固定模型、任务和编排，分别用文本和内部表示通信，再记录一次交接与多次交接后的准确率。两个测点能帮助判断差距是第一跳就出现，还是在后续传递中拉大。</p>

<p lang="en">To evaluate such an interface, hold the models, tasks, and orchestration fixed, and compare text communication with internal representation transfers. Measure accuracy after a single handoff and again after several. Those two measurements can help locate whether the gap appears at the first handoff or grows with subsequent transfers.</p>
