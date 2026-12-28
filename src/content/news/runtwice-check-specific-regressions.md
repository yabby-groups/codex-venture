---
category: "open-source"
summaryEn: "RunTwice documents a way to test whether a supplied mutation is caught, with explicit limits on what the result proves."
summaryZh: "RunTwice 用指定变异检查测试能否捕获具体回归，并说明结果能够证明什么、何时无法定论。"
tags: ["testing", "coding-agents", "mutation-testing"]
titleEn: "RunTwice asks whether tests catch a specific regression"
titleZh: "RunTwice 检查测试能否抓住一个具体回归"
type: "open-source"
version: "README accessed 2026-12-28"
verified: "2026-12-28"
status: "current"
tested: false
project: "e4c5bc6d53e27514ec09e503027815ac6a7a436f6828f31a5d52a8ad69e049d8"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-28T14:00:23+08:00"
sources: [{"title": "RunTwice/runtwice", "url": "https://github.com/RunTwice/runtwice"}]
---
<p lang="zh-CN">代码和测试如果沿用了同一个错误假设，测试全绿也可能漏掉回归。RunTwice 提供一种针对具体风险的检查思路：项目 README 称，其命令行工具可以检查用户指定的变异是否会被测试捕获。</p>

<p lang="en">If code and tests share the same mistaken assumption, a green test suite can still miss a regression. RunTwice offers a way to examine a specific risk: its README says the command-line tool can check whether tests catch a user-supplied mutation.</p>

<p lang="zh-CN">结果的范围需要仔细读：存活变异会让批次失败；即使没有存活变异，未测试的补丁、超时、编译错误或无法识别的失败也会让结果无法定论。被捕获的变异只为所提供的具体改动提供证据，还应检查是否是预期的断言失败。README 也提醒，未更改的文件可能与工作树硬链接，因此构建和测试命令不应改写这些文件。项目采用 MIT 许可；这是文档分析，本站未运行验证。<a href="https://github.com/RunTwice/runtwice">查看项目</a>。</p>

<p lang="en">The result needs careful interpretation: a surviving mutation fails the batch, while untested patches, timeouts, compile errors or unrecognized failures make a run inconclusive even if no mutation survives. A caught mutation is evidence for the exact change supplied, and the project advises checking that the intended assertion failed. It also warns that unchanged files may be hardlinked to the working tree, so build and test commands should leave them intact. The project is MIT-licensed; this is a documentation review, not a test by our editors. <a href="https://github.com/RunTwice/runtwice">View the project</a>.</p>
