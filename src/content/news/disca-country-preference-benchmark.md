---
category: "models"
summaryEn: "DISCA combines survey-grounded persona prompts with fixed-option scores. On MultiTP, it improved agreement with surveyed preferences across all seven frozen models tested."
summaryZh: "DISCA 将基于调查数据的角色提示与固定选项分数结合。在 MultiTP 上，受测的 7 个冻结模型都更接近受访者的偏好分布。"
tags: ["localization", "evaluation", "cultural-alignment"]
titleEn: "A 14B model with DISCA beats a plain 70B model on a preference benchmark"
titleZh: "在一项跨国偏好测试中，加入 DISCA 的 14B 模型超过原版 70B 模型"
editorial: {"score": 76, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T13:46:03+08:00"
sources: [{"title": "Training-Free Cultural Alignment of Large Language Models via Persona Disagreement", "url": "https://arxiv.org/abs/2605.10843"}]
---
<p lang="zh-CN">在覆盖 20 个国家的 MultiTP 基准上，Dao Sy Duy Minh 等人在预印本 v3 中报告，应用 DISCA 的 14B 模型比未经该方法处理的 70B 模型更接近受访者的偏好分布。作者评估的 7 个冻结基座均有改善，其中 6 个的偏差指标下降了 10% 至 24%。</p>

<p lang="en">On MultiTP, a benchmark covering 20 countries, Dao Sy Duy Minh and colleagues report in version 3 of their preprint that a 14B model using DISCA came closer to respondents’ preference distributions than a 70B model without the method. All seven frozen backbones they evaluated improved, with the measured deviation falling by 10% to 24% on six of them.</p>

<p lang="zh-CN">DISCA 为每个国家构造四个基于世界价值观调查微观数据的角色提示，读取模型对固定选项的分数，用角色共识建立初始判断。之后，两次独立细化的结果一致时才采纳调整，并用该国此前的判断形成持续更新的先验。要在本地化问卷里复用这个思路，接口需要返回选项分数，评估还需要有明确来源的人群偏好分布。MultiTP 的结果衡量的是固定选项上的分布贴合度。</p>

<p lang="en">DISCA builds four persona prompts for each country from World Values Survey microdata, reads the model’s scores for fixed answer options, and uses the personas’ consensus as a starting point. It adopts an adjustment only when two independent refinement runs agree, and updates a country-level prior using earlier decisions. A localized questionnaire trial needs both access to option scores and a documented reference distribution for the population. The MultiTP result measures fit to that kind of distribution on fixed-choice questions.</p>
