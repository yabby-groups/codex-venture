---
category: "audio"
summaryEn: "In a SayWhen retail diagnostic, predefined actions landed within 0.3 percentage points of the full policy, giving voice teams a way to decide which lines can play before the user finishes."
summaryZh: "SayWhen 的零售诊断中，预定义动作的提前发声指标与完整策略只差 0.3 个百分点。语音团队可以借此检查哪些首句能提前播出。"
tags: ["saywhen", "voice-agents", "speech-timing"]
titleEn: "What can a voice assistant say before the user finishes?"
titleZh: "用户还没说完，语音助手哪句话可以先播？"
blocks: [{"kind": "notice", "text": {"en": "For each candidate first line, record which plausible continuations still support it, which new detail should cancel queued audio, and when the assistant should wait for the user to finish.", "zh": "为每句候选开场白记下三件事：用户接下来怎么说，这句话仍然成立；听到什么新信息就取消待播语音；什么情况下要等用户说完。"}, "title": {"en": "A first-line review for voice assistants", "zh": "逐句检查语音助手的开场白"}}]
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T16:46:01+08:00"
sources: [{"title": "SayWhen: Set-Valued Semantic Commitment for Low-Regret Early Speech", "url": "https://arxiv.org/abs/2611.31101"}]
---
<p lang="zh-CN">SayWhen 的作者在零售场景诊断中报告，按预定义规则选出可提前说的动作，拿到了 31.7% 的「无后悔提前发声率」，完整策略为 32.0%。这个指标统计的是用户说完之前就已播出、且按评测规则与后续内容相容的发声。两项结果相差 0.3 个百分点。</p>

<p lang="en">In a retail diagnostic, the authors of SayWhen report a 31.7% regret-free early speech rate when predefined rules selected what the assistant could say early. The full policy reached 32.0%. The metric counts early releases that were supported before the user finished and remained compatible with what followed under the study’s scoring rules. The two results were 0.3 percentage points apart.</p>

<p lang="zh-CN">SayWhen 会寻找多种可能后续都支持的动作。如果播放前的新转录让这个动作失去依据，控制器就拦下待播语音。另一项使用预缓存语音的 30 项任务模拟中，有 21 项达到任务级指标。对做语音客服或语音表单的团队，首句脚本可以先按这个条件过一遍：如果用户接下来换一种说法，已经排队的这句话还成立吗？</p>

<p lang="en">SayWhen looks for an action that stays valid across several plausible continuations. If a transcript update invalidates it before playback, the controller blocks the queued audio. In a separate 30-task simulation with cached speech, 21 tasks met the task-level metric. For teams building voice support or spoken forms, the first line is a concrete place to apply the same test. Would the queued line still hold if the user went on to say something different?</p>
