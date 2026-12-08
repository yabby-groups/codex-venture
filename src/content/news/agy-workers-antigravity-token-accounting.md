---
category: "coding"
summaryEn: "In two completed agy-workers scenarios, Antigravity used about half as much uncached input on average. The preliminary benchmark leaves a separate question open for developers weighing delegation: how much quota does the full workflow consume?"
summaryZh: "agy-workers 的两个完成场景里，Antigravity 的未缓存输入平均少了一半。评估要不要把任务交给本机执行端，还得把执行端用量和账户额度算进去。"
tags: ["antigravity", "codex-cli", "deepseek-harness", "token-usage"]
titleEn: "agy-workers cut Antigravity’s uncached input in half. What about quota?"
titleZh: "agy-workers 让 Antigravity 少读一半未缓存输入，额度省了多少？"
blocks: [{"kind": "notice", "text": {"en": "For each task, record Antigravity’s uncached input, worker token usage, and system tokens separately. Compare each account’s reported usage across runs and keep unrelated local jobs out of the measurement window.", "zh": "按任务分别记录 Antigravity 的未缓存输入、执行端的 token 用量和系统 token。对照每次运行时各账户的用量读数，测量期间避开其他本机任务。"}, "title": {"en": "What to track when comparing runs", "zh": "对照测试时记哪些数"}}]
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-09T04:00:36+08:00"
sources: [{"title": "heyikun98-design/agy-workers", "url": "https://github.com/heyikun98-design/agy-workers"}]
---
<p lang="zh-CN">把编码任务交给本机执行端后，agy-workers 的初步测试里，Antigravity 在两个完成的 stream-json 场景中，未缓存输入平均比原生方式少了 51.8%。未缓存输入是本轮没有从缓存复用的输入 token。项目 README 还记录了一个场景，系统 token 增加了 88.2%。</p>

<p lang="en">In agy-workers’ preliminary benchmark, delegating coding work to a local worker reduced Antigravity’s uncached input by an average of 51.8% versus native execution across two completed stream-json scenarios. Uncached input counts input tokens that weren’t reused from cache. The README also reports an 88.2% increase in system tokens in one scenario.</p>

<p lang="zh-CN">按项目的设计，Antigravity 负责规划和验收，Codex CLI 或 DeepSeek Harness 在本机调查、改代码和跑测试。README 中的测试对应提交 4f17032，共三个场景，每组只跑了一次。本机并发活动干扰了账户额度的观测，因此这组数据只能用来对照已报告的 token 指标，账户额度节省仍待测量。<a href="https://github.com/heyikun98-design/agy-workers">项目 README</a></p>

<p lang="en">Antigravity handles planning and verification, while Codex CLI or DeepSeek Harness investigates, edits, and tests locally. The project authors tested three scenarios at commit 4f17032, with one run per group. Concurrent local activity interfered with the account quota readings, so the benchmark supports a comparison of the reported token metrics and leaves account quota savings unmeasured. <a href="https://github.com/heyikun98-design/agy-workers">Project README</a></p>
