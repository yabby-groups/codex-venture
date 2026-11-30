---
category: "models"
summaryEn: "In the MemRU preprint, replacing retrieved images with reference captions improved question answering. The result suggests two places to look when the right screenshot still leads to a wrong answer."
summaryZh: "MemRU 预印本报告，用参考文字描述替换召回的图像后，问答表现有所提升。截图找对却答错时，可以分别检查模型有没有读到关键细节，以及回答时有没有用上它。"
tags: ["vision-language-models", "visual-memory", "memru"]
titleEn: "MemRU asks why vision models get the answer wrong with the right screenshot"
titleZh: "截图找对了，模型为什么还答错？MemRU 把读图和答题分开检查"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-11-30T10:35:31+08:00"
sources: [{"title": "Read Before You Use: Improving Visual Memory Utilization in Vision-Language Models", "url": "https://arxiv.org/abs/2611.33687"}]
---
<p lang="zh-CN">给视觉语言模型的截图已经包含答案，模型还是可能答错。Junseok Kim、Kyungmin Min 和 Kyomin Jung 在 11 月 25 日提交的 MemRU 预印本中报告，用参考文字描述替换记忆中的图像后，模型的问答表现有所提升。作者同时发现，让模型自己生成描述可能漏掉答题所需的细节。</p>

<p lang="en">A vision-language model can get the wrong answer even when the screenshot it receives contains enough evidence. In the MemRU preprint submitted on November 25, Junseok Kim, Kyungmin Min, and Kyomin Jung report that question answering improved when they replaced images in memory with reference captions. They also found that model-generated captions could leave out details needed to answer the question.</p>

<p lang="zh-CN">排查截图问答时，可以先固定已经召回的截图，让模型指出答案所需的具体细节。细节读错了，就先查读图环节。细节读对了但答案仍错，就检查回答时有没有用上它。论文用两阶段训练分别处理这两个问题，先通过监督微调训练模型读取证据，再用强化学习训练模型利用证据回答。这里的排查思路来自论文摘要，适用边界仍需在自己的截图任务上验证。<a href="https://arxiv.org/abs/2611.33687">MemRU 预印本</a></p>

<p lang="en">To debug screenshot question answering, keep the retrieved screenshot fixed and ask the model to identify the specific detail needed for the answer. If it gets the detail wrong, start with image reading. If it gets the detail right but still answers incorrectly, check whether it used that detail in the answer. The paper addresses the two problems in separate training stages, using supervised fine-tuning to teach the model to read evidence and reinforcement learning to teach it to answer with that evidence. The debugging approach draws on the abstract. Its usefulness still needs to be checked on your own screenshot tasks. <a href="https://arxiv.org/abs/2611.33687">MemRU preprint</a></p>
