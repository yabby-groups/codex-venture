---
category: "models"
summaryEn: "Mancelle-3B learns to use a separate control channel during pretraining. Its authors report stronger resistance to counter-steering in their tests than the baselines they compared it with."
summaryZh: "Mancelle-3B 在预训练时学习使用独立控制通道。作者报告，在所测条件下，这套设计比对照方法更能抵抗反向引导。"
tags: ["model-architecture", "model-steering", "agent-security"]
titleEn: "Mancelle gives control signals a separate channel from the start of pretraining"
titleZh: "Mancelle 从预训练开始为模型控制信号单开通道"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-11-29T13:16:11+08:00"
sources: [{"title": "Steerable by Design: Conditional Pretraining for Robust Control of Language Models", "url": "https://arxiv.org/abs/2611.32199"}]
---
<p lang="zh-CN">Mancelle-3B 从预训练开始就接收一条独立的控制信号。编码器把待预测文本的高层语义特征送入控制通道，模型预测下一个 token 时可以读取这些特征，普通 token 流无法写回该通道。Henry Castillo、Yanchen Liu、Claudio Mayrink Verdun 和 Dylan Hadfield-Menell 在 2026 年 11 月 24 日提交的预印本中描述了这套设计。<a href="https://arxiv.org/abs/2611.32199">arXiv 预印本</a></p>

<p lang="en">Mancelle-3B receives a separate control signal from the start of pretraining. An encoder sends high-level semantic features of the upcoming text into the control channel. The model can read those features when predicting the next token, and the ordinary token stream cannot write back into that channel. Henry Castillo, Yanchen Liu, Claudio Mayrink Verdun, and Dylan Hadfield-Menell describe the design in a preprint submitted on November 24, 2026. <a href="https://arxiv.org/abs/2611.32199">arXiv preprint</a></p>

<p lang="zh-CN">作者报告，Mancelle-3B 在黑盒和软提示两类反向引导测试中维持了预设方向，而可比开放模型上的提示引导和激活引导基线在这些测试中未能抵住干扰。作者还用 Mancelle-400M 在控制更严格的基线下复现了这一结果。这些测试衡量的是模型能否维持预设方向。接入网页或文档的 Agent 可以另设一个部署验收判据：读入外部内容后，核对实际执行的工具动作是否全部落在事先授权的范围内，即使内容要求执行超出该范围的动作。</p>

<p lang="en">The authors report that Mancelle-3B held its intended direction in both black-box and soft-prompt counter-steering tests that defeated prompt- and activation-based baselines on comparable open models. They also reproduced the result with Mancelle-400M against a more tightly controlled baseline. These tests measured whether the model stayed on course. For an agent connected to webpages or documents, a separate deployment acceptance criterion is that every tool action actually executed after reading external content stays within the preauthorized scope, even when the content asks for an action outside it.</p>
