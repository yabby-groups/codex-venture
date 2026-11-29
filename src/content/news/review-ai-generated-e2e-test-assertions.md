---
category: "coding"
summaryEn: "Use a test review matrix to see whether an AI-generated test adds a missing assertion or exercises an existing assertion in a scenario the suite has missed."
summaryZh: "用一张用例与行为对照表审查 AI 生成的端到端测试，判断它补上了缺失的断言，还是让已有断言覆盖了遗漏的场景。"
tags: ["end-to-end-testing", "code-review", "ai-coding-assistants"]
titleEn: "Three E2E tests go through login. What does each one actually check?"
titleZh: "三条 E2E 测试都经过登录，各自验证了什么？"
blocks: [{"kind": "notice", "text": {"en": "Mark each behavior as “asserted,” “executed along the way,” or “outside the test path.” For each asserted behavior, note the expected result and the scenario in which it is checked.", "zh": "给每个行为标上「显式断言」「顺路执行」或「不在路径中」。标为「显式断言」时，再记下测试场景和预期结果。"}, "title": {"en": "How to fill in the table", "zh": "对照表怎么填"}}, {"columns": [{"en": "Test case", "zh": "用例"}, {"en": "Login", "zh": "登录"}, {"en": "Product page", "zh": "商品页"}, {"en": "Checkout", "zh": "结账"}], "kind": "facts", "rows": [[{"en": "User can log in", "zh": "用户可以登录"}, {"en": "Asserted", "zh": "显式断言"}, {"en": "Outside the test path", "zh": "不在路径中"}, {"en": "Outside the test path", "zh": "不在路径中"}], [{"en": "Discount displays correctly", "zh": "折扣显示正确"}, {"en": "Executed along the way", "zh": "顺路执行"}, {"en": "Asserted", "zh": "显式断言"}, {"en": "Outside the test path", "zh": "不在路径中"}], [{"en": "User can complete a purchase", "zh": "用户可以完成购买"}, {"en": "Executed along the way", "zh": "顺路执行"}, {"en": "Executed along the way", "zh": "顺路执行"}, {"en": "Asserted", "zh": "显式断言"}], [{"en": "New test in this PR", "zh": "本次 PR 新增用例"}, {"en": "Fill in", "zh": "待填"}, {"en": "Fill in", "zh": "待填"}, {"en": "Fill in", "zh": "待填"}]], "title": {"en": "Test review matrix, adapted from Korzunov’s e-commerce example", "zh": "用例与行为对照表，改编自 Korzunov 的电商案例"}}]
type: "tutorials"
version: "Framework-independent E2E test review based on the 2026-11-25 example"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-11-30T06:01:49+08:00"
sources: [{"title": "What if CI is not a bottleneck?", "url": "https://dev.to/thekashey/what-if-ci-is-not-a-bottleneck-3e0g"}]
---
<p lang="zh-CN">登录成功后，页面跳错了，哪条端到端测试会失败？Anton Korzunov 在 2026 年 11 月 25 日发表的电商案例中列了三条用例。登录、折扣展示和完成购买都经过登录，但只有第一条把登录本身作为验证目标。如果登录故障堵住了后续流程，另外两条也可能失败。要判断它们能否发现跳转错误，还得看测试检查了什么结果。<a href="https://dev.to/thekashey/what-if-ci-is-not-a-bottleneck-3e0g">Korzunov 的原文</a></p>

<p lang="en">Which end-to-end test fails if login succeeds but sends the user to the wrong page? In an e-commerce example published on November 25, 2026, Anton Korzunov lists three test cases. Login, discount display, and purchase completion all pass through login, but only the first directly checks login behavior. A login failure that blocks the rest of the flow could still fail the other two tests. Whether they catch a bad redirect depends on what outcomes they check. <a href="https://dev.to/thekashey/what-if-ci-is-not-a-bottleneck-3e0g">Korzunov’s original article</a></p>

<p lang="zh-CN">审查 AI 补进 PR 的用例时，把它和最接近的已有用例放进同一张表。逐条读断言，再试着补完这句话：「如果＿＿在＿＿场景下出错，这条测试会因为＿＿断言失败。」假设需求是登录后返回原商品页。若新增用例只检查最终能否完成购买，错误跳转仍可能从断言中漏过。可以把返回原商品页写成明确的断言，再检查已有登录用例是否已经覆盖同一个场景。</p>

<p lang="en">When reviewing an AI-generated test in a PR, put it in the same table as the closest existing tests. Read the assertions and finish this sentence: “If ___ goes wrong in the ___ scenario, this test fails at the ___ assertion.” Suppose the requirement is to return the shopper to the original product page after login. If the new test only checks whether the purchase eventually completes, a bad redirect could slip past that assertion. Add an explicit check for the return to the original product page, then see whether an existing login test already covers that scenario.</p>

<p lang="zh-CN">同一个断言用在不同场景，也可能补上缺口。比如已有用例检查从登录页直登后的跳转，新增用例可以检查从商品页发起登录后是否回到原商品页。如果场景和预期结果都相同，可以在评审里要求说明另维护一条用例的理由。这套评审方法来自对公开案例的分析，文中的跳转示例为假设场景。</p>

<p lang="en">An assertion can also fill a gap when it checks a different scenario. An existing test might check the redirect after signing in from the login page, while a new test checks whether signing in from a product page returns the shopper to that page. If both the scenario and the expected result are the same, ask in review what justifies maintaining both tests. This review method is based on the published example, and the redirect scenario is hypothetical.</p>
