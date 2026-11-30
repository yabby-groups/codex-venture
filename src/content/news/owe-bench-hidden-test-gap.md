---
category: "models"
summaryEn: "In the 26-task engineering benchmark, models scored 18 points lower on hidden cases on average and overestimated those scores by 21 points. Teams can check for the same gap with separate acceptance tests."
summaryZh: "这项包含 26 道工程题的基准中，模型在隐藏用例上平均少拿 18 分，又平均高估了自己的隐藏用例成绩 21 分。团队可以用独立验收检查自己的任务有多大落差。"
tags: ["owe-bench"]
titleEn: "Agents scored 18 points lower on hidden cases in OWE-Bench"
titleZh: "换成隐藏用例，Agent 在 OWE-Bench 平均少拿 18 分"
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-11-30T13:35:38+08:00"
sources: [{"title": "OWE-Bench: A long-horizon benchmark for measuring real-world engineering", "url": "https://arxiv.org/abs/2611.30017"}]
---
<p lang="zh-CN">在 OWE-Bench 的 26 项长程工程任务中，受测模型在隐藏用例上的得分平均比在可见用例上低 18 分，对隐藏用例成绩的估计又平均高出实际结果 21 分。这是 Jacob Cole 等人在 11 月 23 日提交的预印本中报告的结果。题目覆盖软件工程、物理工程、机器学习和科学计算，按任务考查速度、成本或准确性等指标。<a href="https://arxiv.org/abs/2611.30017">OWE-Bench 预印本</a></p>

<p lang="en">Across 26 long-horizon engineering tasks in OWE-Bench, the tested models scored an average of 18 points lower on hidden cases than on visible ones. Their estimates of their hidden-case scores exceeded the actual results by 21 points on average. Jacob Cole and colleagues reported the findings in a preprint submitted on November 23. The tasks cover software engineering, physical engineering, machine learning, and scientific computing, with measures such as speed, cost, and accuracy. <a href="https://arxiv.org/abs/2611.30017">OWE-Bench preprint</a></p>

<p lang="zh-CN">论文中的隐藏用例来自工程师可以从题目描述中预期的情况。把复杂改动交给编码 Agent 时，可以照这个思路留一组验收用例。比如做性能优化时，按需求选几种输入规模，各留一批开发时不可见的数据，交付后再测。把 Agent 的自评和验收结果分别记录，便于看出偏差。18 分和 21 分都是这组任务上的平均值，具体项目的差距要靠自己的验收来量。</p>

<p lang="en">The benchmark’s hidden cases cover situations an engineer could reasonably anticipate from the task description. When handing a complex change to a coding agent, apply the same idea to acceptance testing. For a performance optimization, for example, pick input sizes from the requirements and hold back data at each size until delivery. Record the agent’s estimate alongside the measured result so any gap is visible. The 18- and 21-point figures are averages for these benchmark tasks. Your acceptance tests can measure the gap in your own project.</p>
