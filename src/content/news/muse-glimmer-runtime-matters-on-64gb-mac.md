---
category: "coding"
summaryEn: "A nine-task test found Muse Glimmer 1.5 moved from 5/9 failures under Ollama to 8/9 passes under oMLX after tool-call compatibility and caching changes."
summaryZh: "九项任务测试显示，Muse Glimmer 1.5 在 Ollama 下因工具调用故障只完成 5/9，换到 oMLX 并调整缓存后提升到 8/9。"
tags: ["local-llm", "muse-glimmer", "omlx", "ollama", "tool-calling", "mac"]
titleEn: "Muse Glimmer 1.5’s runtime mattered more than its model score"
titleZh: "Muse Glimmer 1.5 的运行栈先于模型分数决定成败"
blocks: [{"kind": "notice", "text": {"en": "The comparison comes from the author's nine-task run on a 64 GB Mac; it is a reported test result, not an independent reproduction.", "zh": "这组对比来自作者在一台 64GB Mac 上进行的九项任务测试，属于作者报告的结果，并非本站独立复现。"}, "title": {"en": "Evidence boundary", "zh": "证据边界"}}, {"kind": "notice", "text": {"en": "The runtime change is the key finding: the same model produced very different outcomes under Ollama and oMLX.", "zh": "关键发现是运行栈变化：同一个模型在 Ollama 和 oMLX 下得出了明显不同的结果。"}, "title": {"en": "What changed", "zh": "变化重点"}}]
type: "stories"
version: "Muse Glimmer 1.5; oMLX 0.8.7; test published 2026-12-20"
verified: "2026-12-24"
status: "current"
tested: false
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-12-24T12:08:57+08:00"
sources: [{"title": "Local LLMs for Day-to-Day Work #2: Muse Glimmer 1.5", "url": "https://thuva4.com/blog/local-llms-for-day-to-day-work-2-muse-glimmer-1-5"}]
---
<h2><span lang="zh-CN">Muse Glimmer 1.5 的问题，先出在运行器</span><span lang="en">Muse Glimmer 1.5’s first problem was the runtime</span></h2>

<p lang="zh-CN">在作者 Thuvarakan Tharmarajasingam 的九项本地知识工作与编程任务中，Muse Glimmer 1.5 在一台 64GB Mac 上使用预发布版 Ollama 时只完成了 5/9 项，耗时 102.6 分钟。两项任务并非因为模型生成了错误文件，而是 Ollama 在工具调用到达代理层之前就拒绝了模型的文件写入调用；市场进入演示文稿因此损失了 21.9 分钟，博客生成任务读入素材后一直耗到 12 分钟上限，两项最终都是 0 分。</p>

<p lang="en">In Thuvarakan Tharmarajasingam’s nine-task local knowledge-work and coding run, Muse Glimmer 1.5 completed only 5 of 9 tasks in 102.6 minutes on a 64 GB Mac with a pre-release Ollama build. The two zeroes were runtime failures rather than bad files: Ollama rejected the model’s file-write tool call before it reached the proxy. The market-entry deck spent 21.9 minutes on repeated failures, while the blog generator read its input and then hit the 12-minute limit.</p>

<h2><span lang="zh-CN">换到 oMLX 后，瓶颈变得可见</span><span lang="en">Switching to oMLX exposed a different result</span></h2>

<p lang="zh-CN">作者改用 oMLX 0.8.7 和 20.6GB 的 oQ4e 构建版本，并开启分页缓存和 8GB 热 RAM 缓存。相同九项任务随后通过 8/9 项，总耗时降到 80.7 分钟，平均得分为 0.98。作者还记录到这次运行复用了 437 万个 prompt-cache tokens。这个结果并不证明 Muse Glimmer 在所有本地环境都优于 Qwen4：Qwen4 在同一套任务中也有 8/9 个输出通过全部检查，主要差异是它有两项超时。</p>

<p lang="en">The author moved to oMLX 0.8.7 with a 20.6 GB oQ4e build and enabled paged caching plus an 8 GB hot RAM cache. On the same nine tasks, Muse then passed 8 of 9 in 80.7 minutes with a 0.98 average score, reusing 4.37 million prompt-cache tokens. That does not establish that Muse Glimmer is broadly better than Qwen4: Qwen4 also produced 8 of 9 outputs that passed every check, with its main weakness being two timeouts.</p>

<h2><span lang="zh-CN">给本地工作流的排查顺序</span><span lang="en">A practical troubleshooting order for local workflows</span></h2>

<ul><li><span lang="zh-CN">先确认运行器是否接受模型的文件写入工具调用；代理日志没有 malformed call 记录，并不代表调用没有在更早一层被拒绝。</span><span lang="en">First verify that the runtime accepts the model’s file-write tool call; an empty malformed-call counter does not rule out rejection at an earlier layer.</span></li><li><span lang="zh-CN">再检查 prefix caching 是否开启。作者的配置在关闭缓存时会反复处理完整对话。</span><span lang="en">Then check whether prefix caching is enabled. In the author’s configuration, disabling it caused the full conversation to be reprocessed each turn.</span></li><li><span lang="zh-CN">最后再比较模型分数和速度；否则运行时崩溃与超时会被误判为模型能力不足。</span><span lang="en">Only then compare model scores and speed; otherwise runtime crashes and timeouts can be mistaken for model limitations.</span></li></ul>

<p lang="zh-CN">这篇测试最有用的结论不是一个通用排行榜，而是一个选型提醒：在需要文件写入和多轮工具调用的 64GB 级 Mac 上，运行栈兼容性可能比模型名称更早决定结果。原文没有提供本站独立复现，也没有覆盖更多硬件、量化版本或 llama.cpp，因此这些数字应被视为该测试环境下的排障线索。</p>

<p lang="en">The useful conclusion is not a universal leaderboard but a selection warning: on a roughly 64 GB Mac workflow that depends on file writes and multi-turn tool use, runtime compatibility may determine the outcome before the model name does. There is no independent reproduction here, and the report does not cover more hardware, quantizations, or llama.cpp, so treat the numbers as troubleshooting evidence for this test setup.</p>
