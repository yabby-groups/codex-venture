---
category: "coding"
summaryEn: "Run-tool trims successful command output and keeps line references for failures. Its design offers a way to pick which logs Claude Code needs in context."
summaryZh: "run-tool 把成功的命令压成一行，报错时保留原日志行号。反复跑测试的开发者可以据此判断哪些输出值得留在 Claude Code 的上下文里。"
tags: ["claude-code", "shell", "context"]
titleEn: "One line for a passing Claude Code test, line numbers for a failure"
titleZh: "Claude Code 跑测试，成功只回一行，失败还能查原日志"
type: "insights"
version: "Project documentation reviewed 2026-12-06"
verified: "2026-12-07"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-07T12:04:48+08:00"
sources: [{"title": "Show HN: Run-tool, keeps shell output out of Claude Code context", "url": "https://github.com/ibrahim-bayer/claude-code-token-optimization-by-tool-call"}]
---
<p lang="zh-CN">Claude Code 反复跑测试时，几百行通过日志往往只回答一个问题：这次过了吗？IB Group 在开发 LeanCart 时做了一个叫 run-tool 的命令运行器。按项目 README 的说明，测试、构建和 lint 等命令成功时只返回一行。失败时，工具按固定规则抽取失败用例、编译错误或堆栈片段，并带上原日志的行号范围。缺了报错前后的细节，就按行号回到磁盘上的完整日志。</p>

<p lang="en">When Claude Code reruns tests, hundreds of lines of passing output often answer one question: did this run pass? IB Group built a command runner called run-tool while developing LeanCart. According to its README, a successful test, build, or lint run returns one line. On failure, the runner extracts details such as failing tests, compiler errors, or stack frames using fixed rules. It includes line ranges so you can go back to the full log on disk for surrounding context.</p>

<p lang="zh-CN">先挑一条通过时最吵、平时只看成败的测试命令。像 git diff 这样的读取命令仍适合保留原文，因为输出本身就是 Claude Code 要分析的材料。IB Group 报告称，在 LeanCart 的 14 天会话样本里，Bash 输出约占全部输入 token 的 27%。这个数字衡量的是该项目的输入构成。本文依据项目文档，未运行工具。<a href="https://github.com/ibrahim-bayer/claude-code-token-optimization-by-tool-call">run-tool 官方仓库</a></p>

<p lang="en">Start with a noisy test whose passing output you usually scan for status alone. Keep the full output of reads like git diff, where the output itself is what Claude Code needs to inspect. IB Group reports that Bash output accounted for about 27% of input tokens in a 14-day sample of LeanCart sessions. That figure measures the input mix for that project. This write-up is based on the documentation. We did not run the tool. <a href="https://github.com/ibrahim-bayer/claude-code-token-optimization-by-tool-call">Official run-tool repository</a></p>
