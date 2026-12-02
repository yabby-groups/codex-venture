---
category: "coding"
summaryEn: "Change a single boundary condition in a temporary copy to see whether an agent-written test catches it. Use a valid input to decide which surviving changes deserve a new assertion."
summaryZh: "在临时副本里改一个边界条件，看看 Agent 写的测试能否发现。再用一个业务上有效的输入，判断是否值得补断言。"
tags: ["mutation-testing", "coding-agents", "breakwater"]
titleEn: "Your agent's tests pass. Try changing one boundary condition."
titleZh: "Agent 写的测试全绿，改一个边界条件再跑一遍"
type: "workflows"
version: "Manual mutation-testing workflow based on the December 1, 2026 source"
verified: "2026-12-02"
status: "current"
tested: false
editorial: {"score": 89, "tier": "featured", "audience": "core"}
published: "2026-12-02T20:03:00+08:00"
sources: [{"title": "Claude writes the tests. Who checks they catch bugs?", "url": "https://dev.to/saadrupai/claude-writes-the-tests-who-checks-they-catch-bugs-215h"}]
---
<p lang="zh-CN">假设业务规则允许订单满 100 元包邮，代码写的是 <code>total &gt;= 100</code>。把它临时改成 <code>total &gt; 100</code>，再跑 Agent 刚补过的测试。如果测试依然全绿，先看有没有用恰好 100 元的订单检查运费，以及断言是否真的检查了包邮结果。</p>

<p lang="en">Suppose orders of $100 or more ship free, and the code says <code>total &gt;= 100</code>. Temporarily change it to <code>total &gt; 100</code> and rerun the tests your agent just added. If they still pass, check whether they exercise an order of exactly $100 and assert that shipping is free.</p>

<p lang="zh-CN">这就是变异测试。先确认原有测试通过，再在临时副本里一次只改一个条件，用相同的测试命令重跑。Breakwater 作者 Shah Ahmed Saad Rupai 在项目介绍中描述了同样的做法。按他的说明，工具会在临时副本逐个替换运算符，并报告哪些改动没有触发测试失败。下面的验收流程可以手动完成。</p>

<p lang="en">This is mutation testing. Verify that the original suite passes, then change one condition at a time in a temporary copy and rerun the same test command. Breakwater creator Shah Ahmed Saad Rupai describes the same approach in his project introduction. He says the tool swaps operators one at a time in a temporary copy and reports which changes leave the suite green. You can do the review manually.</p>

<p lang="zh-CN">遇到没触发失败的改动，先找一个业务上允许、且能让改动前后结果不同的输入。有些差异只会出现在上游已经拒绝的输入上。对包邮例子，恢复原条件，用 100 元订单补一条运费断言，然后确认原实现通过、临时变体失败。把这个输入和预期结果写进 PR，队友就能直接检查这条断言保护了什么。</p>

<p lang="en">For a change that leaves the suite green, look for a valid input that produces different results in the two versions. Some differences only occur on inputs rejected upstream. For the shipping rule, restore the original condition, add an assertion for the $100 order, and confirm that it passes against the original and fails against the temporary variant. Put the input and expected result in the PR so reviewers can see what the assertion protects.</p>
