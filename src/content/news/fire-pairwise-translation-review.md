---
category: "models"
summaryEn: "FiRE compares two translations for faithfulness, fluency, and style. Editors can borrow the three criteria and swap the drafts’ order to spot verdicts that need a human check."
summaryZh: "FiRE 把两份译稿按忠实度、流畅度和风格一致性逐项比较。编辑可以借用这三项标准，再交换译稿顺序，找出需要人工复核的判断。"
tags: ["machine-translation", "evaluation", "localization"]
titleEn: "FiRE gives editors three ways to compare AI translations without a reference"
titleZh: "两版 AI 译文都很顺，FiRE 把选稿拆成三项比较"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-29T17:02:25+08:00"
sources: [{"title": "FiRE: Fine-grained Ranking Evaluation for Machine Translation", "url": "https://arxiv.org/abs/2611.30168"}]
---
<p lang="zh-CN">两版 AI 译文都读得顺，一版仍可能漏掉原文里的条件，另一版也可能把正式语气译得太随意。FiRE 预印本提出一种无需参考译文的评审方法，让现成的大语言模型分别比较两份译稿的忠实度、流畅度和风格一致性。<a href="https://arxiv.org/abs/2611.30168">预印本</a></p>

<p lang="en">Two AI translations can read smoothly even if one drops a condition from the source and the other makes a formal passage too casual. The FiRE preprint proposes a way to compare translations without a reference translation. An off-the-shelf language model judges each pair separately for faithfulness, fluency, and consistency of style. <a href="https://arxiv.org/abs/2611.30168">Preprint</a></p>

<p lang="zh-CN">FiRE 作者在自建的人工标注基准和已有的 MQM 数据集上评估了这种方法。他们报告称，与基于回归和错误分析的评估指标相比，FiRE 的结果与人工比较判断更一致。作者也考察了展示顺序偏差、模型对自身输出的偏好，以及评审如何处理平局。</p>

<p lang="en">The FiRE authors evaluated the method on a benchmark they annotated with human judgments and on existing MQM datasets. They report closer agreement with human comparisons than with regression-based and error-analysis metrics. They also examined presentation-order bias, models’ preference for their own outputs, and how judges handle ties.</p>

<p lang="zh-CN">编辑可以借用这三个维度做盲比。去掉译稿的来源标签，把原文与 A、B 两稿一起交给模型，分别评三项，每项允许判平，并要求指出依据。交换两稿的展示顺序后再评一次。遇到结论翻转，或模型指出某处可能改变原意时，优先人工对照原文。</p>

<p lang="en">Editors can borrow those three criteria for a blind comparison. Remove the labels that identify who or what produced each translation, then give the model the source and both drafts as A and B. Ask it to judge each criterion separately, allow ties, and point to the wording behind each judgment. Run the comparison again with the drafts in reverse order. Check the source yourself when the verdict flips or the model flags a possible change in meaning.</p>
