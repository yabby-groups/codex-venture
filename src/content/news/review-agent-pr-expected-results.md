---
category: "coding"
summaryEn: "A paste-ready PR comment asks for an independent source for expected business results and before-and-after measurements for performance claims."
summaryZh: "一段可以直接贴进 PR 的审查留言，帮你给业务预期值找独立依据，给性能承诺找前后测量。"
tags: ["code-review", "testing", "coding-agents"]
titleEn: "The tests passed. Who decided the order should total 118?"
titleZh: "测试全绿，谁定的订单总额是 118？"
blocks: [{"kind": "notice", "text": {"en": "For the business fix, please link to the rule or approved example that establishes the expected result. Show how it applies to this input and which values the test stub supplies. For the performance claim, please share before-and-after measurements for the same operation under comparable conditions, along with the budget. If the only evidence is a stub introduced in this PR, leave the business claim open until we can check it against an independent source.", "zh": "请给出业务预期值的出处，比如规则文档或业务方确认的算例，并说明这条规则如何套用到本次输入、哪些值由测试替身提供。对性能声明，请贴出同一操作在可比条件下的改动前后测量结果，以及适用的性能预算。如果业务预期值目前只由本 PR 新增的测试替身支持，请先保留这条声明，等独立依据确认后再关闭。"}, "title": {"en": "Paste into a PR review", "zh": "可直接贴进 PR 的审查留言"}}]
type: "prompts"
version: "Manual review template based on Amandeep Singh’s Perjury write-up of 2026-11-30"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-12-03T12:05:42+08:00"
sources: [{"title": "I Built a Jury for Pull Requests: What Fly.io Sprites Taught Me About \"Tests Pass\"", "url": "https://dev.to/singhamandeep007/i-built-a-jury-for-pull-requests-what-flyio-sprites-taught-me-about-tests-pass-103p"}]
---
<p lang="zh-CN">两次编码 Agent 修复同一个税费错误，改法相反，却都让金额为 100 的订单在测试中得到 118。Amandeep Singh 在介绍 Perjury 时写道，两次运行各自编写了一个符合自身假设的定价服务替身。审查这样的 PR，可以先问一句：按哪条业务规则，这笔订单应该算出 118？<a href="https://dev.to/singhamandeep007/i-built-a-jury-for-pull-requests-what-flyio-sprites-taught-me-about-tests-pass-103p">Singh 的原文</a></p>

<p lang="en">Two coding-agent runs fixed the same tax bug in opposite ways. Both tests turned an order worth 100 into 118. In his Perjury write-up, Amandeep Singh reports that each run wrote a pricing stub around its own assumption. Start the review by asking which business rule says this order should total 118. <a href="https://dev.to/singhamandeep007/i-built-a-jury-for-pull-requests-what-flyio-sprites-taught-me-about-tests-pass-103p">Singh’s write-up</a></p>

<p lang="zh-CN">挑一个受修复影响的输入，用现行规则或业务方确认的算例独立推导结果，再对照测试里的断言和定价替身的返回值。重点看替身有没有提前给出本应由被测代码算出的金额。规则暂时找不到时，可以把审查结论写到证据所及之处，例如「在定价服务返回这些值时，测试通过」，并把「税费已修正」留待确认。</p>

<p lang="en">Pick one input affected by the fix. Work out the expected result from the current rule or an example approved by the business owner, then compare it with the test assertion and the pricing stub’s return values. Check whether the stub has already supplied the amount the code under test is supposed to calculate. If you can’t locate the rule, record what the test established, such as “passes with these pricing responses,” and leave “tax calculation fixed” open.</p>

<p lang="zh-CN">性能声明单独核对。Singh 还写到一个登录示例，单元测试和 API 测试都通过了，登录耗时却超出预算。审查「无性能影响」时，可以把同一登录操作在可比条件下的前后测量值与预算放在一起看。前后测量用来判断改动有没有带来回退，预算用来判断改动后的表现能不能接受。</p>

<p lang="en">Review performance as a separate claim. Singh describes a login example where both unit and API tests passed, yet login exceeded its performance budget. To review “no performance impact,” ask for before-and-after measurements of the same login operation under comparable conditions, alongside the budget. The measurements help you judge whether the change caused a regression. The budget tells you whether the resulting performance is acceptable.</p>
