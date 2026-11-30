---
category: "models"
summaryEn: "One DeepSeek-V2-Lite comparison produced perplexities of 17.21 and 258,621.64 with the same experts disabled. The experiment gives inference-engine maintainers a variable to isolate when pruning causes quality to collapse."
summaryZh: "DeepSeek-V2-Lite 的一组实验停用了同一批专家，两种实现的困惑度却分别为 17.21 和 258,621.64。裁减后质量骤降时，可以固定专家集合，单独检查权重处理。"
tags: ["mixture-of-experts", "inference", "routing"]
titleEn: "Disabling the same MoE experts gave wildly different results depending on their weights"
titleZh: "停用同一批 MoE 专家，权重处理能让困惑度从 17 跳到 25.9 万"
editorial: {"score": 76, "tier": "standard", "audience": "vertical"}
published: "2026-11-30T14:15:49+08:00"
sources: [{"title": "Matching the Training-Time Weight Rule in Inference-Time Expert Deactivation", "url": "https://arxiv.org/abs/2611.05804"}]
---
<p lang="zh-CN">在 DeepSeek-V2-Lite 的一组对照中，停用同一批专家，采用冻结方案时困惑度为 17.21，重新归一化剩余专家权重时则达到 258,621.64。Hao Cheng 等人在 11 月 23 日修订的 arXiv 预印本 v2 中比较了四个模型家族的五个指令微调检查点。结果显示，停用专家后，剩余权重的处理方式可能大幅改变输出质量。</p>

<p lang="en">With the same experts disabled in one DeepSeek-V2-Lite comparison, perplexity was 17.21 under the freezing scheme and 258,621.64 when the remaining expert weights were renormalized. Hao Cheng and colleagues compared five instruction-tuned checkpoints from four model families in the second version of their arXiv preprint, revised November 23. The results show how sharply the treatment of surviving weights can affect output quality after expert deactivation.</p>

<p lang="zh-CN">作者指出，训练时使用原始路由概率和使用归一化权重的模型，最容易出问题的停用实现不同。推理引擎维护者遇到质量骤降时，可以先查训练时的权重规则，再固定剩余专家集合，只改权重处理做对照。论文还分别评估了选择题和自由生成。排查时，也可以把困惑度、答题准确率和生成表现分开看。</p>

<p lang="en">The authors found that the deactivation method with the highest loss depended on whether training used raw routing probabilities or normalized weights. When quality drops sharply, inference-engine maintainers can check the training-time rule, hold the surviving experts fixed, and vary only how their weights are handled. The paper also evaluated multiple-choice answers and free-form generation separately. Track perplexity, answer accuracy, and generation behavior as distinct signals when diagnosing a regression.</p>
