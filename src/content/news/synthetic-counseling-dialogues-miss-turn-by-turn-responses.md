---
category: "models"
summaryEn: "Across ten counseling datasets, researchers found gaps in how generated responses picked up on the previous turn. They report releasing 2,050 synthetic dialogues and an evaluation framework."
summaryZh: "研究者比较十个咨询数据集，发现合成对话在承接上一轮信息时仍有差距。作者称已发布 2,050 段合成对话及评估框架。"
tags: ["synthetic-data", "evaluation", "counseling-dialogues"]
titleEn: "Synthetic counseling dialogues can end plausibly and still miss what the client just said"
titleZh: "合成咨询对话结局可信，回应却可能接不住来访者刚说的话"
editorial: {"score": 72, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T06:02:29+08:00"
sources: [{"title": "Right Destination, Wrong Journey: Synthetic Counseling Dialogues Miss Human Interactional Dynamics", "url": "https://arxiv.org/abs/2611.31686"}]
---
<p lang="zh-CN">合成咨询对话可以有可信的结局，咨询者逐轮回应来访者的方式却仍与真人对话有差距。11 月 25 日通告的一篇预印本比较了十个真人、重构和合成咨询数据集。作者报告，调整生成方式能缩小部分整段对话的轨迹差距，例如改变对话中何时出现好转。咨询者根据来访者刚刚表达的内容作出回应这一点，在不同模型和生成方法下仍较难复现。</p>

<p lang="en">Synthetic counseling dialogues can end plausibly while still falling short of human conversations in how the counselor responds from turn to turn. A preprint announced November 25 compares ten human, reconstructed, and synthetic counseling datasets. The authors report that changes to generation can narrow some gaps in how the overall dialogue unfolds, including when improvement appears. How a counselor responds to what the client just said remained harder to reproduce across models and generation methods.</p>

<p lang="zh-CN">验收这类语料时，可以分开检查对话结局是否合理、好转何时出现，以及咨询者的下一句是否接住了来访者刚表达的信息。最后一项尤其关系到语料能否用于评测逐轮回应。作者称随研究发布了三套受控合成数据集，共 2,050 段对话，并附有标注和评估框架。<a href="https://arxiv.org/abs/2611.31686">预印本</a></p>

<p lang="en">When reviewing this kind of data, check three things separately: whether the ending is plausible, when improvement appears, and whether the counselor’s next turn picks up on what the client just shared. That last check matters when the dataset will be used to evaluate turn-by-turn responses. The authors report releasing three controlled synthetic datasets totaling 2,050 dialogues, along with annotations and an evaluation framework. <a href="https://arxiv.org/abs/2611.31686">Preprint</a></p>
