---
category: "models"
summaryEn: "In Masahiro Kato’s preprint, revised knowledge cards and graph schemas both gain on held-out generated questions. On human questions, their average scores move in opposite directions."
summaryZh: "Masahiro Kato 的预印本里，改过的知识卡和图谱结构都在留出的生成题上提分。换成真人问题，图谱平均得分上升，知识卡却下降。"
tags: ["rag", "knowledge-bases", "evaluation"]
titleEn: "Generated questions gave revised knowledge cards a pass. Human questions exposed a regression"
titleZh: "知识卡改完后，生成题提分，真人提问却掉分"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-02T18:00:51+08:00"
sources: [{"title": "Knowledge-Base Gradient Descent: Self-Structuring Learning through Question Answering", "url": "https://arxiv.org/abs/2611.34841"}]
---
<p lang="zh-CN">用答错的问题来改知识库，知识卡在留出的生成题上得分更高，遇到真人问题却平均掉分。Masahiro Kato 11 月 25 日提交的 arXiv 预印本报告了这个分歧。同一组对照中，图谱结构的平均得分在两类题上都有提升。</p>

<p lang="en">Revise a knowledge base using questions it got wrong, and its knowledge cards can score higher on held-out generated questions while losing ground on human-written ones. That’s the split Masahiro Kato reports in an arXiv preprint submitted November 25. The graph schemas improved on average on both sets of questions.</p>

<p lang="zh-CN">Kato 的方法先比较知识库给出的回答与预期答案，据此提出结构改动。每轮都按新结构重建知识库，只有学习损失下降才保留改动，再用同一批源材料上的其他问题评估留下的结构。实验把多篇研究论文合为一份长文档，以 Answer F1 衡量回答与参考答案的吻合程度。</p>

<p lang="en">Kato’s method uses gaps between expected answers and the answers produced with the current knowledge base to propose structural edits. Each round rebuilds the knowledge base and keeps the edit if the learning loss drops. The retained structure is evaluated on other questions about the same source material. The experiments used bundles of research papers as long documents and measured answer overlap with references using Answer F1.</p>

<p lang="zh-CN">如果正准备凭一批自动生成的题决定是否迁移知识库结构，可以另外留一批真人问题，改动前后各跑一遍，把两类分数分开看。Kato 报告的结果说明，只看生成题的得分，可能会漏掉知识卡在真人提问上的退步。<a href="https://arxiv.org/abs/2611.34841">arXiv 预印本</a></p>

<p lang="en">If you’re using generated questions to decide whether to migrate a knowledge base, set aside a separate batch of questions from real users. Run both sets before and after the change and report the scores separately. In Kato’s experiments, the generated-question score alone would have missed the decline for knowledge cards on human questions. <a href="https://arxiv.org/abs/2611.34841">arXiv preprint</a></p>
