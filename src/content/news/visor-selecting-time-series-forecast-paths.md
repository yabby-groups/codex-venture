---
category: "models"
summaryEn: "VISOR uses a vision-language model to select one sampled forecast path. The study evaluates the shape of the path alongside pointwise error."
summaryZh: "VISOR 用视觉语言模型从采样结果中挑出一条预测轨迹，同时把轨迹形状和逐点误差纳入评估。"
tags: ["time-series", "forecasting", "vision-language-models"]
titleEn: "When the median flattens a peak, VISOR picks a forecast path"
titleZh: "中位数抹平预测尖峰时，VISOR 从候选中挑一条走势"
editorial: {"score": 76, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T02:31:18+08:00"
sources: [{"title": "VISOR: A Vision-Language Selector for Multimodal Time-Series Forecasting", "url": "https://arxiv.org/abs/2611.31780"}]
---
<p lang="zh-CN">如果几条负载预测都出现尖峰，只是时间各不相同，逐时取中位数就可能把尖峰压平。VISOR 预印本提出先从时序预测模型采样多条未来轨迹，再把它们画在同一张图里，让视觉语言模型结合文本信息选出其中一条。负责生成候选轨迹的模型本身不读取文本。</p>

<p lang="en">If several load forecasts contain a spike at different times, taking the median at each time step can flatten the spike. The VISOR preprint proposes sampling several future trajectories from a time-series forecaster, plotting them together, and asking a vision-language model to pick one using textual context. The model that generates the candidates does not receive the text.</p>

<p lang="zh-CN">训练选择器时，作者用逐点误差和整条轨迹的形状共同衡量候选。作者报告，在覆盖十个数据集的三个基准上，VISOR 在点预测和波动性两方面的平均排名均居首。给定摘要只支持这一汇总结果。</p>

<p lang="en">To train the selector, the authors scored candidates on both pointwise error and the shape of the full trajectory. They report that VISOR ranked first on average for both point forecasting and volatility across three benchmarks covering ten datasets. The available abstract supports that aggregate result.</p>

<p lang="zh-CN">如果预测要用于排班或容量规划，可以用现有预测做一次离线比较。把选出的轨迹与逐时中位数一起对照实际数据，除了看逐点误差，也检查峰值的高度和出现时间。选择器只能从已有轨迹里挑选，因此还要先看采样结果有没有覆盖业务关心的峰值情形。</p>

<p lang="en">For staffing or capacity planning, an offline comparison can use forecasts you already have. Compare the selected trajectory and the pointwise median against actual observations, tracking peak size and timing alongside pointwise error. The selector can only choose among the sampled paths, so first check whether those paths cover the peak scenarios that matter to the decision.</p>
