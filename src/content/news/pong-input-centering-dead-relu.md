---
category: "models"
summaryEn: "Subtracting the average Pong screen revived most ReLU units after a frozen random encoder, prompting the authors to revisit what live-unit counts can tell them about game complexity."
summaryZh: "减去 Pong 的平均画面后，冻结随机编码器下一层的大部分 ReLU 恢复活跃。这个对照促使作者修正了用存活单元数衡量游戏复杂度的解释。"
tags: ["reinforcement-learning", "relu", "frozen-encoders"]
titleEn: "Subtracting the average Pong screen revived most of the dead ReLUs"
titleZh: "减去 Pong 的平均画面后，大部分失活的 ReLU 恢复了"
editorial: {"score": 80, "tier": "standard", "audience": "adjacent"}
published: "2026-11-30T00:02:51+08:00"
sources: [{"title": "Why Units Die in the Layer After a Frozen Random Encoder, and What the Number of Live Units Measures", "url": "https://arxiv.org/abs/2611.29752"}]
---
<p lang="zh-CN">从 Pong 的输入中减去平均画面后，冻结随机编码器下一层的 64 个 ReLU 单元里，仍有活跃输出的单元从 3 至 6 个增至 59 至 63 个。预印本作者此前把存活单元数当作游戏复杂度的指标。这次实验表明，光是改变同一游戏的输入处理方式，就能大幅改变这个数。</p>

<p lang="en">After the researchers subtracted the average Pong screen from the input, the number of active ReLU units in the layer after a frozen random encoder rose from 3–6 out of 64 to 59–63. The preprint’s authors had previously treated the live-unit count as a measure of game complexity. This experiment shows how much the count can change when the same game’s input is preprocessed differently.</p>

<p lang="zh-CN">作者观察到，当这一层的输入离零更远、相对波动又较小时，会有更多单元失活。Pong 明亮且大多不变的画面正好能产生这种偏移。如果冻结视觉编码器后的层大量失活，可以先量一量输入均值相对于波动有多大，再固定编码器，对照中心化前后的活跃单元数和训练进度。</p>

<p lang="en">The authors found that more units died when the layer’s inputs sat farther from zero relative to how much they varied. Pong’s bright, mostly static screen can produce that offset. If many units after a frozen visual encoder go dead, measure the input mean relative to its variation, then hold the encoder fixed and compare active-unit counts and training progress with and without centering.</p>
