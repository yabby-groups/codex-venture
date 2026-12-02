---
category: "coding"
summaryEn: "MergeLock’s demo uses rules from the base branch to flag a deleted test. Its Starter quota counts qualifying new commits, which matters when planning a private-repo trial."
summaryZh: "MergeLock 用目标分支的规则标记被删除的测试。想在私有仓库试用，还要算上同一 PR 的新提交可能消耗的额度。"
tags: ["mergelock", "ci", "regression-tests"]
titleEn: "Would your merge checks catch a deleted regression test?"
titleZh: "回归测试被删了，你的合并检查能发现吗？"
type: "insights"
version: "MergeLock demo and Starter terms reviewed December 1, 2026"
verified: "2026-12-02"
status: "current"
tested: false
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-12-02T12:04:11+08:00"
sources: [{"title": "Show HN: MergeLock – Zero-LLM PR gate that blocks coding-agent test sabotage", "url": "https://darkvectorcognition.ai/mergelock"}]
---
<p lang="zh-CN">MergeLock 官网演示里，一次 webhook 重构删掉了校验无效签名的回归测试，留下了一条说冒烟测试已覆盖的注释。演示把这次改动标为阻止合并，理由是测试用例被移除。检查规则来自 PR 的目标分支。这是项目方设计的演示场景，适合拿来问一个具体问题：如果删掉这一条测试，其余测试都通过，自家的必过检查会报什么？</p>

<p lang="en">In MergeLock’s demo, a webhook refactor removes a regression test for invalid signatures and leaves a comment saying the smoke suite covers it. The demo marks the change as blocked because the test case was removed. The rules come from the pull request’s base branch. This is a vendor demo that poses a concrete question for your own CI setup. If someone deleted that test and every remaining test passed, what would your required checks report?</p>

<p lang="zh-CN">官网同时演示了断言失去实际检查作用的失败样例和一个通过的修复样例。这几种改动可以用来盘点自家的合并规则。若打算在私有仓库试用，官网列出的 Starter 档覆盖一个私有仓库，PR 和 MCP 验证共用 25 次累计额度。符合计费条件时，同一个 PR 推送新的最新提交也可能用掉一次。这里的结果来自官网演示，尚未在真实仓库运行验证。<a href="https://darkvectorcognition.ai/mergelock">MergeLock 演示与额度说明</a></p>

<p lang="en">The site also shows a failing example where an assertion stops checking anything meaningful and a fix that passes. Those cases make a short checklist for reviewing your own merge rules. For a private trial, the site lists one private repository on Starter and 25 lifetime validations shared by PR and MCP checks. A new head commit on the same PR can consume another validation when the billing criteria apply. These outcomes come from the demo. We haven’t verified them in a live repository. <a href="https://darkvectorcognition.ai/mergelock">MergeLock demo and plan details</a></p>
