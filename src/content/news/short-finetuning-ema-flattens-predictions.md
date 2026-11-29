---
category: "models"
summaryEn: "In a 400-label conductivity experiment, the weight average still gave initialization a 16% share at the end of fine-tuning. Removing EMA raised the prediction slope from 0.64 to 0.97."
summaryZh: "在一项使用 400 个标注样本的导电率实验中，微调结束时 EMA 仍给初始化权重保留了 16% 的占比。移除 EMA 后，预测斜率从 0.64 升到 0.97。"
tags: ["fine-tuning", "ema", "regression"]
titleEn: "Weight averaging flattened predictions in a 400-label fine-tuning run"
titleZh: "只有 400 个标签时，权重滑动平均压平了一次微调的预测"
editorial: {"score": 72, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T22:45:43+08:00"
sources: [{"title": "Weight Averaging at Small Budgets Confounds Formula-Labeled Pretraining in Microstructure-Property Regression: A Pre-Specified Study with Post Hoc Rechecks", "url": "https://arxiv.org/abs/2611.29876"}]
---
<p lang="zh-CN">在一项只有 400 个标注样本的模拟导电率实验中，研究者移除权重指数移动平均（EMA）后，预测斜率从 0.64 升到 0.97。在原先的微调日程结束时，衰减系数为 0.995、未经偏差校正的 EMA 仍有 16% 的权重来自初始化模型。<a href="https://arxiv.org/abs/2611.29876">微观结构属性回归预印本</a></p>

<p lang="en">In a simulated conductivity experiment with 400 labeled examples, removing exponential moving averaging (EMA) raised the prediction slope from 0.64 to 0.97. At the end of the original fine-tuning schedule, the initial model still accounted for 16% of the weight in the average, which used a decay of 0.995 without bias correction. <a href="https://arxiv.org/abs/2611.29876">Microstructure regression preprint</a></p>

<p lang="zh-CN">如果短程微调后预测值挤在很窄的区间，可以先核对 EMA 的实际更新次数，再用同一验证集比较原始权重与平均权重的预测斜率和误差。在这项研究中，预训练图像与下游图像的导电相对比度极性也有差异。作者每种极性只做了三次预训练，该差异的影响仍未确定。</p>

<p lang="en">If predictions cluster in a narrow range after a short fine-tuning run, check how many EMA updates actually occurred, then compare the prediction slope and error of the raw and averaged weights on the same validation set. In this study, pretraining and downstream images also differed in the contrast polarity of the conductive phases. With three pretraining runs per polarity, the effect of that difference remained unresolved.</p>
