---
category: "coding"
summaryEn: "A developer’s example shows why passing tests need both the requested commit and the worker’s actual checkout to establish what was verified."
summaryZh: "一次新旧代码测试结果相同的例子，说明异步测试需要同时记录目标提交和工作机实际检出的提交。"
tags: ["testing", "git", "agents"]
titleEn: "A passing test needs to say which commit it tested"
titleZh: "测试通过后，还要确认工作机测的是哪个提交"
type: "workflows"
version: "作者于 2026 年 12 月 19 日公开的示例"
verified: "2026-12-21"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-21T00:05:04+08:00"
sources: [{"title": "Both Test Runs Passed. Which Commit Did My Worker Test?", "url": "https://dev.to/netbka/both-test-runs-passed-which-commit-did-my-worker-test-23nm"}]
---
<p lang="zh-CN">测试通过两次，结果却只有一次回答了当前问题：Peter Mamrukov 说，他把一个限制从 10 改到 12，分别在旧代码和新代码上运行测试，两次都是两项通过、一项跳过，退出码为 0。只看绿灯，无法知道结果覆盖的是哪个版本。</p>

<p lang="en">Two test runs passed, but only one answered the current question. Peter Mamrukov says he changed a limit from 10 to 12 and ran the tests on both the old and new code. Each run reported two passes, one skip, and exit code 0. The green result alone did not identify which version had been tested.</p>

<p lang="zh-CN">Mamrukov 的做法是给任务记录目标 Git 提交，再让工作机用 <code>git rev-parse HEAD</code> 读取实际检出的提交并比较。关键是实际值来自执行测试的环境，而不是把请求中的提交号原样抄进结果。异步交付测试时，也应保留跳过项：通过的检查不等于所有检查都运行过。这个例子来自作者的项目说明，并非本站独立测试。</p>

<p lang="en">Mamrukov’s approach records the requested Git commit with the job, then has the worker read its actual checkout with <code>git rev-parse HEAD</code> for comparison. The distinction is that the actual value comes from the environment running the tests, rather than being copied from the request. An asynchronous result should also retain skipped tests: passing checks do not mean every check ran. This example comes from the author’s project account and was not independently tested by this publication.</p>
