---
category: "coding"
summaryEn: "A dashboard can count every refusal correctly and still attribute it to the wrong rule. Two regression tests check the recorded reason and whether the decision was counted twice."
summaryZh: "拒绝总数对得上，看板仍可能把事件归给错误的规则。用两条回归测试分别查拒绝原因和重复上报。"
tags: ["agent-observability", "metrics", "regression-testing"]
titleEn: "Two regression tests for an agent’s refusal metrics"
titleZh: "拒绝总数对得上？给 Agent 的拒绝指标补两条测试"
type: "tutorials"
version: "Tool-call refusal instrumentation, based on Qingfeng’s December 2026 write-up"
verified: "2026-12-14"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-14T04:02:41+08:00"
sources: [{"title": "Your refusal counter is right, and still lying to you", "url": "https://dev.to/galagent/your-refusal-counter-is-right-and-still-lying-to-you-jk2"}]
---
<p lang="zh-CN">一次工具调用被拒绝，两条规则同时命中。如果检查逻辑把事件归给先匹配的规则，拒绝总数仍会加一，按原因拆开的看板却可能记错。Qingfeng 在记录 Agent 拒绝指标的文章里还指出了另一种故障：检查函数和调用方的错误处理各记了一次，同一个决定就贡献了两次拒绝。<a href="https://dev.to/galagent/your-refusal-counter-is-right-and-still-lying-to-you-jk2">Qingfeng 的原文</a></p>

<p lang="en">A tool call is denied and two rules match. If the check assigns the event to whichever rule matches first, the total still goes up by one, but the reason breakdown can be wrong. Qingfeng describes a second failure in a write-up on agent refusal metrics. The check and the caller’s error handler can both record the denial, counting the same decision twice. <a href="https://dev.to/galagent/your-refusal-counter-is-right-and-still-lying-to-you-jk2">Qingfeng’s write-up</a></p>

<p lang="zh-CN">沿用 Qingfeng 的设计，把一次拒绝表示成一条终态记录，要求记录里有一个原因，并从一个地方发出。第一条用例构造一次同时命中规则 A 和 B 的工具调用。若产品规定 B 优先，就断言这次调用被拒绝，且只记录 B 对应的原因。第二条用例从调用方入口发起一次会被拒绝的调用，让检查函数返回拒绝，并让调用方走完错误处理。捕获两处发出的记录，断言这次决策恰好产生一条终态记录，拒绝总数比调用前恰好多一。</p>

<p lang="en">Following Qingfeng’s design, represent each refusal as a single final decision record with one required reason, emitted from one place. For the first test, construct a tool call that matches rules A and B. If your product gives B priority, assert that the call is denied and that B’s reason is the only one recorded. For the second test, send a call that will be denied through the caller’s normal entry point. Let the check return the denial and the caller finish handling the error. Capture records emitted by both layers and assert that the decision produces exactly one final record and that the refusal total increases by exactly one.</p>
