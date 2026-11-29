---
category: "models"
summaryEn: "CivilTime-Bench found that prompts often improve output formatting, while accuracy gains vary. Scheduling developers can test calendar boundaries separately from response shape."
summaryZh: "CivilTime-Bench 发现，提示往往能改善输出格式，时间计算准确率的提升却因模型而异。排程系统可以把日历边界运算和格式合规分开验收。"
tags: ["scheduling", "time-zones", "benchmarks"]
titleEn: "Valid JSON can still put a meeting in the hour that never happened"
titleZh: "JSON 格式合规，排程 Agent 仍可能把会议排进不存在的一小时"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-29T20:32:14+08:00"
sources: [{"title": "When 1+1 $\\neq$ 2: Benchmarking Civil-Time Reasoning in Large Language Models", "url": "https://arxiv.org/abs/2611.29972"}]
---
<p lang="zh-CN">在实行夏令时、春季从 02:00 跳到 03:00 的地区，01:59 再过一分钟就是 03:00。排程 Agent 即使输出符合约定的 JSON，也可能把结果填成 02:00。CivilTime-Bench v1 的作者测试了七个语言模型，发现强调输出约定的提示往往能改善格式合规性，准确率是否提高则因模型而异。</p>

<p lang="en">In a time zone where clocks spring forward from 2:00 to 3:00 a.m., one minute after 1:59 a.m. is 3:00. A scheduling agent can still put 2:00 in a perfectly valid JSON response. The authors of the CivilTime-Bench v1 preprint tested seven language models. Prompts that spelled out the output contract often improved format compliance, while accuracy gains varied by model.</p>

<p lang="zh-CN">在两套评估均有有效结果的模型中，微调后的精确匹配率在合成评估集上为 74.6% 至 86.6%，在 HumanTime-500 上为 36.6% 至 45.2%。如果你用模型解析会议或提醒，可以让模型提取日期、时区和重复规则，再由日期时间库执行运算。回归测试应分别断言输出格式和计算结果，并覆盖春季跳时、半小时时区偏移和 ISO 周跨年归属。</p>

<p lang="en">Among models with valid results on both evaluations, fine-tuned exact-match scores ranged from 74.6% to 86.6% on the synthetic evaluation and from 36.6% to 45.2% on HumanTime-500. If you use a model to parse meetings or reminders, have it extract the date, time zone, and recurrence rule, then let a date-time library do the arithmetic. Assert format and computed values separately in regression tests, including spring-forward gaps, half-hour offsets, and ISO week-year boundaries.</p>
