---
category: "models"
summaryEn: "Most wrong answers changed after another inference budget. In the same Sudoku study, exploiting puzzle symmetries improved accuracy more than extending recurrence at matched compute."
summaryZh: "再给一轮推理预算，多数错解会变化。在同一项数独研究中，利用题面对称性带来的准确率增益，在同预算下超过了直接延长递归。"
tags: ["recurrent-reasoning", "sudoku", "inference-compute"]
titleEn: "Sudoku symmetries beat extra recurrence at the same compute budget"
titleZh: "同样的推理预算，变换数独题面比延长递归更有效"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-29T19:03:19+08:00"
sources: [{"title": "When Wrong Answers Remain Unsettled: Failure Dynamics in Recurrent Reasoners", "url": "https://arxiv.org/abs/2611.28971"}]
---
<p lang="zh-CN">一个 2700 万参数的递归推理模型停在数独错解上，再给它一轮推理预算，只有 18% 的错误答案保持原样。预印本作者在 Sudoku-Extreme 上测试分层推理模型 HRM，发现答对时有 95% 的答案保持原样。这里测的是答案是否变化，变化之后是否解对是另一项指标。</p>

<p lang="en">When a 27-million-parameter recurrent reasoner stopped on a wrong Sudoku answer, only 18% of those answers stayed the same after another inference budget. Testing a Hierarchical Reasoning Model (HRM) on Sudoku-Extreme, the preprint authors found that 95% of correct answers stayed the same. This measures whether an answer changes. Whether the new answer is correct is a separate metric.</p>

<p lang="zh-CN">在作者的同预算比较中，加噪后重选使准确率提高 4.8 个百分点，直接延长递归提高 5.6 个百分点，利用数独对称性变换输入提高 34.6 个百分点。答对时更稳定的排序在另外五个设置中也出现了，固定的 50% 稳定率阈值却未能通用。有合法输入变换的求解任务可以把它纳入同预算对照，并单独验证稳定性是否适合作为停机信号。</p>

<p lang="en">In the authors’ compute-matched comparison, adding noise and reselecting raised accuracy by 4.8 percentage points, extending recurrence by 5.6, and augmenting the input with Sudoku symmetries by 34.6. Correct answers were also more stable in five further settings, while a fixed 50% persistence threshold failed to generalize. For solvers with valid input transformations, the experiment suggests including those transformations in compute-matched comparisons and testing separately whether answer stability works as a stopping signal.</p>
