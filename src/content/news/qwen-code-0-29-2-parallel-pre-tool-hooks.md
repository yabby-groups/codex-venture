---
category: "coding"
summaryEn: "Independent tool calls can now run their pre-tool hooks concurrently. In Qwen Code’s six-read fixture, median time dropped from about 1.90 seconds to 0.39 seconds."
summaryZh: "相互独立的工具调用现在可以并行跑前置钩子。官方六次读取测试的中位耗时从约 1.90 秒降到 0.39 秒。"
tags: ["qwen-code", "tool-hooks", "coding-agents"]
titleEn: "Qwen Code 0.29.2 runs pre-tool hooks in parallel for independent calls"
titleZh: "Qwen Code 0.29.2 并行执行独立工具调用的前置钩子"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-02T10:00:32+08:00"
sources: [{"title": "Release v0.29.2", "url": "https://github.com/QwenLM/qwen-code/releases/tag/v0.29.2"}]
---
<p lang="zh-CN">Qwen Code 12 月 2 日发布的 v0.29.2 让相互独立的工具调用可以并行执行各自的 <code>PreToolUse</code> 钩子。这类钩子在工具运行前触发，例如团队可以用它先检查一次文件读取请求。按发布说明的六次读取测试，该夹具的中位耗时从 1,897.54 毫秒降至 385.31 毫秒。</p>

<p lang="en">Qwen Code v0.29.2, released December 2, runs <code>PreToolUse</code> hooks concurrently for independent tool calls. These hooks run before a tool starts, for example to check a request to read a file. In the six-read fixture reported in the release notes, median time fell from 1,897.54 ms to 385.31 ms.</p>

<p lang="zh-CN">如果 Agent 批量读文件时容易卡顿，可以选一组相互独立的读取请求，把前置钩子的等待与模型响应时间分开记录，再比较升级前后的结果。发布说明里的数字只覆盖那组测试，实际收益取决于自己的钩子耗时和调用是否独立。<a href="https://github.com/QwenLM/qwen-code/releases/tag/v0.29.2">官方发布说明</a></p>

<p lang="en">If your agent stalls while reading several files, pick a batch of independent reads and time the pre-tool waits separately from the model response, then compare before and after upgrading. The release figures cover that fixture alone. Your results will depend on how long your hooks take and whether the calls are independent. <a href="https://github.com/QwenLM/qwen-code/releases/tag/v0.29.2">Official release notes</a></p>
