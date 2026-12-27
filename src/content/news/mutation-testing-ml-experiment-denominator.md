---
category: "coding"
summaryEn: "A researcher’s deliberate denominator error passed 26 checks. The example suggests a focused way to test whether an ML metric’s calculation is actually constrained."
summaryZh: "研究者故意改错统计分母，26 项检查仍然通过。这个例子提示如何针对机器学习指标的计算语义设计检查。"
tags: ["machine-learning", "testing", "mutation-testing"]
titleEn: "An ML metric’s denominator was wrong, but all 26 checks passed"
titleZh: "机器学习指标的分母错了，26 项检查却全部通过"
type: "workflows"
version: "2026-12-27 作者报告的定向变异测试"
verified: "2026-12-28"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-28T04:06:13+08:00"
sources: [{"title": "I Injected 16 Bugs Into My ML Experiment. The Tests Caught Only 5.", "url": "https://dev.to/necoz/i-injected-16-bugs-into-my-ml-experiment-the-tests-caught-only-5-1nfa"}]
---
<p lang="zh-CN">实验统计的分母改错后，相关的 26 项检查仍全部通过。Pavel Kazantsev 在自己的机器学习实验代码上报告了这个例子：他在临时副本中每次故意植入一个缺陷，用测试是否失败来检查测试本身。16 个定向变异中，5 个被捕获，11 个漏过；这些是人为植入的改动，不是原项目中发现的缺陷。</p>

<p lang="en">After the denominator of an experiment statistic was deliberately changed, all 26 relevant checks still passed. Pavel Kazantsev reports this example from his machine-learning experiment code: he planted one defect at a time in disposable copies and checked whether the tests failed. Of 16 targeted mutations, five were caught and 11 escaped; these were deliberate changes, not defects discovered in the original project.</p>

<p lang="zh-CN">这种方法叫变异测试：对代码做一处有意的改动，再看测试能否识别它。漏过的变异提示测试可能没有约束某种错误，但不能证明改过的代码正确。作者说明，项目历史上的完整测试套件有 479 项，而每次变异运行的是覆盖相关实验阶段的 26 项检查；因此这个结果只描述所选变异和检查的组合。</p>

<p lang="en">The method is called mutation testing: make a deliberate change to code, then see whether the tests detect it. An escaped mutation points to a possible gap in the checks; it does not establish that the changed code is correct. Kazantsev says the historical project-wide suite contained 479 tests, while each mutation ran against 26 checks covering the relevant experiment stage. The result therefore describes that particular selection of mutations and checks.</p>

<p lang="zh-CN">维护评测或分析代码时，可以从最影响结论的指标开始：先用少量数据手算预期值，再写测试固定分子、分母和结果；随后在可丢弃的副本中有意修改分母，检查测试是否失败。这是根据作者案例提出的检查方法，并非对其后续测试效果的复现。<a href="https://dev.to/necoz/i-injected-16-bugs-into-my-ml-experiment-the-tests-caught-only-5-1nfa">原文</a>介绍了实验背景。</p>

<p lang="en">For evaluation or analysis code, start with a metric that matters to the conclusion: calculate an expected value by hand from a small dataset, then add a test that fixes the numerator, denominator and result. In a disposable copy, deliberately change the denominator and check that the test fails. This is a suggested check based on the author’s example, not a reproduction of any later testing results. The <a href="https://dev.to/necoz/i-injected-16-bugs-into-my-ml-experiment-the-tests-caught-only-5-1nfa">original article</a> describes the experiment’s context.</p>
