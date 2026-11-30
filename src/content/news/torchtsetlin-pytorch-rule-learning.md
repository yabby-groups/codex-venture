---
category: "open-source"
summaryEn: "The MIT-licensed package gives PyTorch teams a rule-learning baseline that uses familiar device placement and checkpointing, with an explicit update call for each mini-batch."
summaryZh: "这个 MIT 许可包让 PyTorch 团队沿用熟悉的设备迁移和存档方式，同时通过独立的批次更新接口训练可审查的规则。"
tags: ["pytorch", "tsetlin"]
titleEn: "torchtsetlin brings rule-learning classifiers into PyTorch"
titleZh: "torchtsetlin 把能学习逻辑规则的分类器带进 PyTorch"
editorial: {"score": 68, "tier": "standard", "audience": "adjacent"}
published: "2026-11-30T14:45:43+08:00"
sources: [{"title": "torchtsetlin: Fast, Interpretable Tsetlin Machines for PyTorch", "url": "https://arxiv.org/abs/2611.28195"}]
---
<p lang="zh-CN">torchtsetlin 把学习逻辑规则的 Tsetlin 机封装成 PyTorch 模块。负责更新规则的自动机状态存在张量缓冲区里，可以用 <code>.to(device)</code> 移动到目标设备，再用 <code>state_dict()</code> 保存。训练时，每个小批次调用一次 <code>update(x, y)</code>，通过奖励和惩罚更新状态。</p>

<p lang="en">torchtsetlin packages Tsetlin machines, which learn logical rules, as PyTorch modules. The automata that update the rules keep their state in a tensor buffer, so you can move it with <code>.to(device)</code> and save it with <code>state_dict()</code>. During training, one <code>update(x, y)</code> call per mini-batch updates the state through rewards and penalties.</p>

<p lang="zh-CN">Vajira Thambawita、Pål Halvorsen 和 Ole-Christoffer Granmo 在 11 月 20 日提交的预印本中介绍了这个采用 MIT 许可的包。对已经用 PyTorch 做分类、还要审查模型学到哪些规则的团队，它提供了一个能沿用现有设备管理和存档方式的基线。作者报告，十个基准上的准确率与既有实现相当。训练加速来自同一 GPU 上与其他 Tsetlin 实现的对照，两个最小基准未取得文中报告的加速。<a href="https://arxiv.org/abs/2611.28195">项目入口与作者的基准结果</a></p>

<p lang="en">Vajira Thambawita, Pål Halvorsen, and Ole-Christoffer Granmo describe the MIT-licensed package in a preprint submitted November 20. For teams that already classify data in PyTorch and need to inspect the rules a model learns, it offers a baseline that fits their existing device and checkpoint workflows. The authors report comparable accuracy to existing implementations across ten benchmarks. Their training speedups come from comparisons with other Tsetlin implementations on the same GPU, with the two smallest benchmarks outside the reported speedup ranges. <a href="https://arxiv.org/abs/2611.28195">Project links and the authors’ benchmark results</a></p>
