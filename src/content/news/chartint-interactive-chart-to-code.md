---
category: "coding"
summaryEn: "ChartInt defines expected states for events such as hover, giving frontend teams a way to turn interactive chart behavior into repeatable acceptance checks."
summaryZh: "ChartInt 为悬停等事件预设目标状态。前端团队可以借用同样的方法，把生成图表的交互行为写成可重复的验收用例。"
tags: ["chart-to-code", "frontend-testing", "benchmarks"]
titleEn: "ChartInt tests what generated charts do when you hover"
titleZh: "ChartInt 检查 AI 生成的图表在鼠标悬停后会做什么"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-11-29T06:45:16+08:00"
sources: [{"title": "Beyond Static Charts: Benchmarking Interactive Chart-to-Code Generation for MLLMs", "url": "https://arxiv.org/abs/2611.31345"}]
---
<p lang="zh-CN">一张复刻得很像的图表，鼠标移到数据点上却可能弹出错误的数值。ChartInt 把这类行为纳入图表转代码的评测。作者在预印本中介绍了 2,779 个标注样例，覆盖悬停、高亮和工具提示等交互，也包含更新数据和调整样式的编辑任务。</p>

<p lang="en">A recreated chart can look spot-on and still show the wrong value when you hover over a data point. ChartInt brings those behaviors into chart-to-code evaluation. Its creators describe 2,779 annotated examples in the preprint, covering interactions such as hover, highlight, and tooltips, as well as editing tasks such as updating data and adjusting styles.</p>

<p lang="zh-CN">为了让动态行为可以重复检查，作者先定义交互后的目标状态，再按固定方式触发事件。这个思路也能用在看板的代码评审里。挑一个数据点，约定悬停后工具提示应显示哪个数值、哪个对象应被高亮，再把动作和预期状态一起写进验收用例。</p>

<p lang="en">To make dynamic behavior repeatable, the authors define the expected state after an interaction and then trigger the event deterministically. The same idea fits a dashboard code review. Pick a data point, specify the value the tooltip should show and the object that should highlight on hover, then put both the action and expected state into an acceptance check.</p>
