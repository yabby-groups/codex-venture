---
category: "coding"
summaryEn: "A fetal heart-rate research prototype scored a trace with a 17-minute gap at the end. A paired regression test holds the missing-sample count constant and checks whether the scoring gate notices where the gap falls."
summaryZh: "一个胎心研究原型在最后 17 分钟空白时仍然出分。把缺失样本数固定，只移动缺口，就能测试时序质量检查是否会在末段数据不足时拒绝出分。"
tags: ["time-series", "signal-quality", "regression-testing"]
titleEn: "Test whether a gap at the end of a time series should block scoring"
titleZh: "时序末段缺数据，模型还会出分吗"
type: "workflows"
version: "CTG-Escalate retrospective research prototype as described 2026-12-03"
verified: "2026-12-04"
status: "current"
tested: false
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-12-04T12:00:31+08:00"
sources: [{"title": "What a missing signal taught me about building CTG-Escalate", "url": "https://dev.to/sumit0rn/what-a-missing-signal-taught-me-about-building-ctg-escalate-2dlc"}]
---
<p lang="zh-CN">一条胎心记录的最后 17 分钟完全空白，CTG-Escalate 仍然给出了分数。Sumit Mishra 在 2026 年 12 月 3 日的开发记录中解释，原型的质量检查只统计整小时有多少样本缺失，遗漏了缺口的位置。CTG-Escalate 是回顾性研究原型，适用范围限于研究。它设有独立的质量检查，可以在出分前拒绝信号不足的输入。<a href="https://dev.to/sumit0rn/what-a-missing-signal-taught-me-about-building-ctg-escalate-2dlc">作者的开发记录</a></p>

<p lang="en">The final 17 minutes of one fetal heart-rate trace were blank, and CTG-Escalate still produced a score. In a December 3, 2026 development write-up, Sumit Mishra explained that the prototype’s quality check counted missing samples across the hour and overlooked where they fell. CTG-Escalate is a retrospective research prototype for research use only. Its separate quality check can withhold a score when the signal is inadequate. <a href="https://dev.to/sumit0rn/what-a-missing-signal-taught-me-about-building-ctg-escalate-2dlc">Mishra’s write-up</a></p>

<p lang="zh-CN">从同一段完整的等间隔时序做两份测试输入，保持窗口长度和缺失样本数相同。一份把缺口分散在前面，保留末段。另一份把同样数量的缺失样本集中到结尾。先断言两份输入的原始有效覆盖率相同，再分别记录预处理后进入质量检查的有效覆盖率和末段连续缺失时长。填补短缺口可能改变预处理后的覆盖率，把这两个阶段的覆盖率都记下来，就能定位差异在哪一步出现。</p>

<p lang="en">Build two test inputs from the same complete, regularly sampled series, with identical window lengths and missing-sample counts. Scatter one set of gaps earlier in the window and leave the end intact. Put the same number of missing samples at the end of the other input. Assert that raw coverage is equal, then record the valid coverage and continuous gap at the end of each input as it reaches the quality check after preprocessing. Filling short gaps can change coverage. Recording it at both stages shows where the inputs begin to differ.</p>

<p lang="zh-CN">如果模型要求最近一段有观测数据，就用自己的输入要求设定允许的末段空窗，构造一条明确超过上限的测试输入。断言系统返回「信号不足」，并且响应里没有分数。分散缺失的输入只在满足其余质量条件时才应通过。这里的 17 分钟是作者记录的故障细节，成对用例的通过条件取决于你自己的模型。</p>

<p lang="en">If your model requires recent observations, use its input requirements to set the maximum trailing gap and construct a test that clearly exceeds it. Assert that the system reports inadequate signal and returns no score. Expect the scattered-gap input to pass only if it meets the other quality criteria. The 17 minutes describe the failure Mishra reported. Your model determines the pass criteria for the paired test.</p>
