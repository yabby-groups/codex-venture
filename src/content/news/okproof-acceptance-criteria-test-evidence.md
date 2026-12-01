---
category: "open-source"
summaryEn: "The open-source tool flags acceptance criteria that lack evidence from passing tests. Its Playwright reporter counts only expect steps, which can affect how a review reads a green test run."
summaryZh: "这个开源工具会标出缺少通过测试支持的验收条件。用 Playwright 时，报告器只统计 expect 步骤，已有断言的测试也可能被记为零断言。"
tags: ["okproof", "testing", "playwright", "coding-agents"]
titleEn: "CI passed. Which acceptance criteria still lack test evidence?"
titleZh: "CI 绿了，okproof 帮你找出哪些验收条件还缺测试证据"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-02T06:00:56+08:00"
sources: [{"title": "okproof/okproof", "url": "https://github.com/okproof/okproof"}]
---
<p lang="zh-CN">Agent 交了 PR，CI 也绿了。哪条验收条件还缺测试证据？okproof 的 README 描述了一种逐条核对的做法：有通过的测试支持，就记录对应证据；缺少证据，就把那条验收条件标为未举证。审 PR 时，可以从这些条目入手，直接回看对应的测试报告。</p>

<p lang="en">The agent opened a PR and CI passed. Which acceptance criteria still lack test evidence? The okproof README describes a criterion-by-criterion check that records supporting evidence from passing tests and flags criteria that remain unproven. Those flags give PR reviewers a place to start when they go back through the test reports.</p>

<p lang="zh-CN">如果用的是 Playwright，碰到未举证的条目，可以先看测试用了哪种断言。README 说明，okproof 的 Playwright 报告器只统计 <code>expect</code> 步骤。只用 <code>node:assert</code> 或 Chai 写断言的测试可能被记为零断言，在严格断言模式下仍可能无法为验收条件举证。README 也指出，相关性匹配只对英文做词干处理。用中文写验收条件或测试名称时，值得人工核对测试是否真的覆盖了该条需求。</p>

<p lang="en">For Playwright, check which assertion library the test uses when a criterion comes back unproven. According to the README, okproof’s Playwright reporter counts only <code>expect</code> steps. A test that relies solely on <code>node:assert</code> or Chai can register zero assertions and leave a criterion unproven in strict assertion mode. Relevance matching also reduces words to their stems only in English, so reviewers working with Chinese criteria or test names should check the proposed matches by hand.</p>

<p lang="zh-CN">本文依据项目文档整理，编辑部未运行该工具。<a href="https://github.com/okproof/okproof">okproof 官方仓库</a></p>

<p lang="en">This report draws on the project documentation. We did not run the tool. <a href="https://github.com/okproof/okproof">Official okproof repository</a></p>
