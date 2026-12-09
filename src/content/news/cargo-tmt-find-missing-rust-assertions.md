---
category: "coding"
summaryEn: "When a Rust test suite lets a deliberate code change through, cargo tmt’s README says the tool can suggest an input or assertion that would catch it."
summaryZh: "当 Rust 测试放过一个故意改错的实现时，cargo tmt 的项目文档称，它能给出可抓住该错误的输入或断言建议。"
tags: ["rust", "mutation-testing", "code-review"]
titleEn: "Rust tests are green. What wrong implementation would they let through?"
titleZh: "Rust 测试全绿，换个错误实现还会过吗？"
type: "insights"
version: "Rust implementation · Rust 1.88+"
verified: "2026-12-10"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-10T00:03:37+08:00"
sources: [{"title": "Show HN: Targeted Mutation Testing – Observation-guided mutation testing tool", "url": "https://github.com/t-k/targeted-mutation"}]
---
<p lang="zh-CN">AI 同时写了 Rust 实现和测试，套件全绿，评审时仍可以追问一句：把业务规则写错，测试会失败吗？<code>cargo tmt</code> 用变异测试来找这类漏检。它检查现有测试能否识别人为引入的代码变化。项目 README 给出的特色是，当某个改错的实现仍能通过测试时，工具会指出可以用来抓住它的具体输入或断言。</p>

<p lang="en">An AI-written Rust patch comes with a passing test suite. Would those tests fail if the implementation got a business rule wrong? <code>cargo tmt</code> uses mutation testing to probe that question by checking whether the tests detect deliberate code changes. The project README describes its distinguishing feature: when a changed implementation still passes, the tool suggests a specific input or assertion that would expose it.</p>

<p lang="zh-CN">评审时，可以先挑一个对应业务规则的建议。比如，若规则要求金额满 100 元就适用折扣，而测试只检查了 99 元和 101 元，可以补一条金额恰好为 100 元的断言。这个例子说明了怎样使用建议。每条结果都只对应被检查的那种代码变化。Rust 版要求 Rust 1.88 或更新版本，本文依据 README，未运行该工具。<a href="https://github.com/t-k/targeted-mutation">targeted-mutation 官方仓库</a></p>

<p lang="en">In review, start with a suggestion tied to a business rule. Suppose a discount applies at $100 and the suite checks only $99 and $101. An assertion at exactly $100 would test the boundary. That is an illustrative example of how to use a suggestion. Each finding is specific to the code change examined. The Rust implementation requires Rust 1.88 or later. This write-up is based on the README, and we did not run the tool. <a href="https://github.com/t-k/targeted-mutation">Official targeted-mutation repository</a></p>
