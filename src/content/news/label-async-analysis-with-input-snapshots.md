---
category: "coding"
summaryEn: "When an AI explanation arrives after a dashboard refresh, its reading can look wrong. Label the input snapshot and check the UI with a delayed-response test."
summaryZh: "AI 解释返回时，仪表盘可能已经刷新。给结果标上输入快照，再用一次延迟返回的测试确认读者能分清两个读数。"
tags: ["angular", "telemetry", "ui-testing"]
titleEn: "Show which reading your AI analysis used"
titleZh: "给仪表盘的 AI 解读标上它用的那一帧"
blocks: [{"kind": "notice", "text": {"en": "Pass if the live panel shows 105.4°C and the analysis card shows 100.6°C with a label that identifies sample 7 as its input.", "zh": "实时面板显示 105.4°C，分析卡片显示 100.6°C，并明确标出分析用的是第 7 个采样点，即可通过验收。"}, "title": {"en": "What to assert", "zh": "验收条件"}}]
type: "tutorials"
version: "Angular 22 demo · synthetic telemetry"
verified: "2026-12-07"
status: "current"
tested: false
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-07T04:02:26+08:00"
sources: [{"title": "The AI Was Right, but the UI Made It Look Wrong", "url": "https://dev.to/soumayaerradi/the-ai-was-right-but-the-ui-made-it-look-wrong-4901"}]
---
<p lang="zh-CN">点下「分析」时，冷却液温度是 100.6°C。等解释返回，仪表盘已经显示 105.4°C。这两个数字分别来自第 7 和第 23 个采样点。Soumaya Erradi 在 Angular 22 演示里用同一条合成遥测流对照了两种界面，让差异一目了然：实时读数会继续更新，解释仍对应发出请求时采集的数据。<a href="https://dev.to/soumayaerradi/the-ai-was-right-but-the-ui-made-it-look-wrong-4901">作者的演示说明</a></p>

<p lang="en">You click Analyze at 100.6°C. By the time the explanation arrives, the dashboard reads 105.4°C. Those values come from samples 7 and 23, respectively. Soumaya Erradi uses the same synthetic telemetry stream in two Angular 22 views to show how the live reading can move on while the explanation still describes the data captured when the request started. <a href="https://dev.to/soumayaerradi/the-ai-was-right-but-the-ui-made-it-look-wrong-4901">Author’s demo write-up</a></p>

<p lang="zh-CN">在自己的仪表盘里，发出分析请求时保存一份输入快照，也就是当时提交的读数及其采样编号或采集时间。把这份快照和该请求绑定。结果返回后，在分析卡片上标出「分析输入为第 7 个采样点」，实时面板继续显示最新读数。如果界面用时间标注，就显示输入的采集时间。</p>

<p lang="en">In your dashboard, capture an input snapshot when you send the analysis request. Keep the submitted reading and its sample number or capture time with that request. When the result arrives, label the analysis card “Based on sample 7” and let the live panel keep showing the latest reading. If your UI uses timestamps, show when the input was captured.</p>

<p lang="zh-CN">把延迟返回写进界面测试。先在第 7 个采样点发起分析，让响应保持等待。把实时读数推进到第 23 个采样点，再让响应返回。固定这三个动作的顺序，就能用合成数据复现问题。</p>

<p lang="en">Turn the delayed response into a UI test. Start an analysis at sample 7 and hold the response. Advance the live display to sample 23, then release the response. That sequence reproduces the timing problem with synthetic data.</p>
