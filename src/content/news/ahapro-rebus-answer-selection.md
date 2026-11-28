---
category: "models"
summaryEn: "A rebus benchmark for 11 models shows why correction tests should track whether a model spots the conflict, finds a better candidate, and actually picks it."
summaryZh: "AhaPro 用字谜观察 11 个模型的纠错过程。评测时分别记录发现冲突、提出更好候选和最终选答，可以定位失败发生在哪一步。"
tags: ["reasoning", "benchmarks", "evaluation"]
titleEn: "Models can find the right rebus answer and still pick the wrong one"
titleZh: "模型解字谜时找到了正确答案，最终仍可能选错"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T03:01:19+08:00"
sources: [{"title": "AhaPro: A Process-level Rebus benchmark for probing Aha moments in LLM reasoning", "url": "https://arxiv.org/abs/2611.31268"}]
---
<p lang="zh-CN">模型在解字谜时找到了更好的答案，最终却仍可能交出较差的那个。AhaPro 预印本的作者在 11 个模型的可见推理过程中观察到，模型常常提出更好的候选后没有采纳，也会发现现有答案与线索冲突，却没能作出有效修订。<a href="https://arxiv.org/abs/2611.31268">AhaPro 预印本</a></p>

<p lang="en">A model can find a better answer to a rebus puzzle and still submit a worse one. In the visible reasoning of 11 models, the AhaPro authors observed frequent cases where models proposed a better candidate and passed it over. Models also spotted conflicts between an answer and the clues without making an effective revision. <a href="https://arxiv.org/abs/2611.31268">AhaPro preprint</a></p>

<p lang="zh-CN">作者的多分支搜索实验把答案选择列为从找到正确答案到完成纠错的一个瓶颈。给能看到中间候选的复核流程做评测时，可以分开记录三个结果：模型有没有发现矛盾、有没有提出更好的候选、最终选中了哪个。这样就能区分测试中的两种失败：模型始终没找到正确答案，或是找到了却没选它。论文报告的观察限于字谜评测。</p>

<p lang="en">The authors’ multi-branch search experiment identified answer selection as one bottleneck between finding the right answer and correcting the original one. When evaluating a review workflow that exposes intermediate candidates, track three outcomes separately. Did the model spot the conflict? Did it produce a better candidate? Which answer did it ultimately choose? That distinguishes failures to find the right answer from failures to select it. The paper’s observations come from rebus puzzles.</p>
