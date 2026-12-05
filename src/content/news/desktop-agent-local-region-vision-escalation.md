---
category: "coding"
summaryEn: "A TypeScript controller checks small regions locally and calls a vision model when uncertainty, timeouts, or unexpected screens warrant a wider look."
summaryZh: "一个 TypeScript 控制器把常规检查留给按钮、进度条等局部区域，遇到识别不确定、超时或画面不符预期时，再请视觉模型看更多画面。"
tags: ["desktop-automation", "vision", "typescript"]
titleEn: "Let desktop agents watch the progress bar before calling a vision model"
titleZh: "桌面 Agent 等进度条时，可以先只看那一小块"
type: "workflows"
version: "Controller design described 2026-12-05"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-06T04:01:47+08:00"
sources: [{"title": "Stop Sending Full Screenshots Every Tick: ROI-Based Desktop Reflexes + Grok Vision", "url": "https://dev.to/yhs0719yhs/stop-sending-full-screenshots-every-tick-roi-based-desktop-reflexes-grok-vision-31ai"}]
---
<p lang="zh-CN">桌面 Agent 等进度条走完时，可以先盯住进度条所在的那块屏幕。윤현서 在作者文章中介绍了自己写的 TypeScript 控制器 <code>roi-reflex-controller</code>。它平时检查按钮、进度条等局部区域，遇到识别不确定、局部处理失败或超时、界面状态与预期不符时，再把画面交给视觉模型判断。<a href="https://dev.to/yhs0719yhs/stop-sending-full-screenshots-every-tick-roi-based-desktop-reflexes-grok-vision-31ai">作者原文</a></p>

<p lang="en">While a desktop agent waits for a progress bar, it can watch the part of the screen that contains the bar. In their write-up, 윤현서 describes a TypeScript controller called <code>roi-reflex-controller</code> that routinely checks small areas such as buttons and progress bars. It sends a frame to a vision model when a local check is uncertain, a local response fails or times out, or the screen differs from the expected state. <a href="https://dev.to/yhs0719yhs/stop-sending-full-screenshots-every-tick-roi-based-desktop-reflexes-grok-vision-31ai">Author’s write-up</a></p>

<p lang="zh-CN">可以先用一段布局固定的等待流程试这套分工。圈出进度条，写明局部检查能识别的状态，比如还在进行或已经完成。再列出需要看更大范围的情形，比如进度条突然消失，或者等到超时仍没看到预期结果。作者的实现通过可替换接口接入视觉模型，Grok Vision 是其中一个适配器。点击等桌面输入执行前，还要经过单独的 <code>ActionGate</code> 检查。</p>

<p lang="en">Try the split on a wait step with a stable layout. Mark the progress-bar region and specify the states a local check can recognize, such as running or complete. Then decide when the agent needs a wider view, for example when the bar disappears unexpectedly or the wait times out before completion. The author connects vision models through a replaceable interface, with Grok Vision as one adapter. A separate <code>ActionGate</code> checks clicks and other desktop inputs before execution.</p>

<p lang="zh-CN">这个设计把模型调用集中到局部检查处理不了的时刻。窗口位置或缩放变化频繁时，固定区域可能错过状态变化，实际调用次数要看这些异常出现得多频繁。本文依据作者说明整理，调用量和延迟仍待实测。</p>

<p lang="en">The design reserves model calls for moments the local checks can’t resolve. If a window moves or changes scale often, a fixed region can miss state changes, and call volume will depend on how often those exceptions occur. This workflow is drawn from the author’s description. Call volume and latency remain untested here.</p>
