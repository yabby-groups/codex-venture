---
category: "coding"
summaryEn: "ESM-Bench’s audit found two distinct gaps in patch grading. Pattern checks could pass patches that failed to apply, and an applicable reference patch could still overwrite a value it was meant to set."
summaryZh: "ESM-Bench 的审计发现，模式检查会放过无法应用的补丁，而能应用的参考补丁也可能在后续赋值中覆盖目标结果。"
tags: ["coding-agents", "evaluation", "earth-system-models"]
titleEn: "Five ESM-Bench patches failed to apply. Text checks still returned three passes"
titleZh: "ESM-Bench 的五份样例补丁都无法应用，文本检查却给了三次通过"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-11-30T15:16:08+08:00"
sources: [{"title": "ESM-Bench: A Benchmark for Evaluating Whether AI Agents Understand Earth System Model Physics and Code", "url": "https://arxiv.org/abs/2611.28477"}]
---
<p lang="zh-CN">ESM-Bench 的五份归档补丁样例都无法应用到随附的起始文件，但文本模式检查器仍给出了三次通过。Koutian Wu 等人在 11 月 21 日提交的 arXiv 预印本中报告了这一发现。对靠匹配代码片段给编程 Agent 打分的团队来说，补丁能否实际应用，是模式匹配之前就能核验的一关。</p>

<p lang="en">None of the five archived patch fixtures in an ESM-Bench audit applied to its supplied starting files, yet text-pattern checkers returned three passes. Koutian Wu and colleagues reported the finding in an arXiv preprint submitted November 21. For teams scoring coding agents by matching code patterns, patch application is a check they can run before looking for the expected text.</p>

<p lang="zh-CN">这套地球系统模型评测的 v5 语料包含来自六个代码仓库的 60 项任务，参考补丁都能应用到对应的起始文件。不过，作者检查 VIC 的一份参考修改时发现，代码里保留的一条赋值会覆盖原本按植被类型设置的反照率。评审这类补丁时，可以先确认补丁能应用，再用小用例验证目标行为，并核对参考实现是否也满足同一要求。</p>

<p lang="en">Version 5 of the Earth system model benchmark contains 60 tasks from six repositories, and every reference patch applied to its corresponding starting files. In one VIC reference change, however, the authors found that a retained assignment overwrote the intended vegetation-specific albedo. A review can start by applying the patch, then use a focused test to check the intended behavior and verify that the reference implementation meets the same requirement.</p>

<p lang="zh-CN">论文报告的是语料和局部检查器的审计结果。完整的专家验证、Agent 横向比较和全模型运行仍待开展。</p>

<p lang="en">The paper reports an audit of the corpus and its local checkers. Full expert validation, comparisons across agents, and full-model runs remain open.</p>
