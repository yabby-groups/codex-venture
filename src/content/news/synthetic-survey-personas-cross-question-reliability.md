---
category: "models"
summaryEn: "A preprint found that synthetic respondents’ views on unrelated issues were more tightly correlated than humans’ views. It also tested a way to reduce that gap while retaining stability across repeat surveys."
summaryZh: "预印本发现，合成受访者在无关议题上的立场比真人更容易绑在一起。研究还测试了缩小这一差距、同时保留重测稳定性的方法。"
tags: ["synthetic-personas", "surveys", "model-evaluation"]
titleEn: "Synthetic surveys can match the percentages and still get people wrong"
titleZh: "逐题比例对得上，合成问卷仍可能把人的立场写得太一致"
editorial: {"score": 81, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T20:15:57+08:00"
sources: [{"title": "Latent-Predisposition Personas for Heterogeneous and Reliable LLM Survey Simulation", "url": "https://arxiv.org/abs/2611.29805"}]
---
<p lang="zh-CN">一份合成问卷可以逐题对上总体比例，同时让同一个人的立场显得过分一致。11 月 24 日公布的一篇预印本比较了三类模型和三份美国调查，发现合成受访者在无关议题上的意见相关程度达到真人样本的 1.6 至 4.6 倍。作者用调高采样温度等常见办法削弱这种关联时，也观察到回答变得更不稳定。在 Qwen 的十天重测中，这些办法的重测信度只有真人水平的 33% 至 59%。</p>

<p lang="en">A synthetic survey can match the overall percentages question by question while making each respondent’s views look too tightly aligned. A November 24 preprint comparing three model families and three U.S. surveys found that synthetic respondents’ opinions on unrelated issues were 1.6 to 4.6 times as correlated as those of human respondents. Common adjustments such as raising the sampling temperature weakened those correlations but also made answers less stable. In Qwen’s ten-day retest, those adjustments delivered 33% to 59% of human test–retest reliability.</p>

<p lang="zh-CN">作者提出给每个合成受访者分配相对其党派典型立场的稳定偏离。在把重测信度调到与真人相当时，这种方法在所报告的六组模型与调查组合中，跨题相关性误差均为所比较方法中最低，但误差仍大于两组真人样本之间的差异。用合成样本预演问卷时，可以把逐题比例、跨题相关性和同一批人物的重测信度放在一起验收。<a href="https://arxiv.org/abs/2611.29805">调查模拟预印本</a></p>

<p lang="en">The authors gave each synthetic respondent stable deviations from their party’s typical positions. At matched human-level test–retest reliability, the method had the lowest cross-question correlation error of the methods compared in all six reported model–survey combinations. Its error still exceeded the differences between human samples. When piloting a questionnaire with synthetic respondents, check per-question proportions, cross-question correlations, and the stability of answers when you survey the same personas again. <a href="https://arxiv.org/abs/2611.29805">Survey simulation preprint</a></p>
