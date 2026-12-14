---
category: "coding"
summaryEn: "A free-shipping example shows how a passing report can outlive the code it tested, and why reviewers should bind results to the file they inspect."
summaryZh: "免运费门槛的边界案例说明，测试通过后代码仍可能被改坏；审查时需要确认报告对应当前文件。"
tags: ["testing", "code-review", "agents"]
titleEn: "Passing tests can describe the wrong version of the code"
titleZh: "测试全绿，审查的代码却是另一版"
blocks: [{"kind": "notice", "text": {"en": "Reusable handoff record\nTested file: [path or identifier]\nRevision or content hash at test time: [revision or hash]\nTest result: [cases and outcome]\nCurrent revision or hash at review: [revision or hash]\nDecision: If the identifiers match, review the results for that version; if they differ, rerun the tests against the current file and record the new result.\n\nExample from the shipping scenario\nTested file: shipping.py\nAt test time: version with the >= condition; exact revision or hash not supplied.\nResult: Three boundary cases passed, according to the example’s report.\nAt review: version with the > condition; exact revision or hash not supplied.\nDecision: The contents differ, so the old report cannot establish the result for the current file. Rerun the cases against it.", "zh": "可复用的交接记录\n被测文件：[路径或标识]\n测试时的版本或内容哈希：[版本或哈希]\n测试结果：[用例和结果]\n审查时的当前版本或哈希：[版本或哈希]\n处理：标识一致时，审查该版本对应的结果；不一致时，针对当前文件重跑测试并记录新结果。\n\n免运费场景填写示例\n被测文件：shipping.py\n测试时：使用 >= 条件的版本；材料未给出具体版本号或哈希。\n结果：示例报告称三个边界用例通过。\n审查时：使用 > 条件的版本；材料未给出具体版本号或哈希。\n处理：文件内容不同，旧报告不能证明当前文件的测试结果，应针对当前文件重跑用例。"}, "title": {"en": "Test handoff record", "zh": "测试交接记录"}}]
type: "workflows"
version: "Python shipping-threshold example"
verified: "2026-12-15"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-15T04:00:26+08:00"
sources: [{"title": "Passing Tests for the Wrong Version", "url": "https://dev.to/alexander_iwizard/passing-tests-for-the-wrong-version-4ede"}]
---
<p lang="zh-CN">测试报告全绿，审查的代码却仍在免运费门槛上收费。在 <a href="https://dev.to/alexander_iwizard/passing-tests-for-the-wrong-version-4ede">Alex Agafonov 的示例</a>中，达到 5,000 卢布应免运费；测试通过后，条件从 <code>&gt;=</code> 被改成 <code>&gt;</code>，旧报告却没有变化。于是，审查者看到的通过结果描述的是改动前的文件。</p>

<p lang="en">A test report is green, yet the code under review still charges delivery at the free-shipping threshold. In <a href="https://dev.to/alexander_iwizard/passing-tests-for-the-wrong-version-4ede">Alex Agafonov’s example</a>, orders of 5,000 rubles or more should ship free. After the tests passed, the condition changed from <code>&gt;=</code> to <code>&gt;</code>, while the old report stayed in place. The passing result therefore described the file before the change.</p>

<p lang="zh-CN">把测试结果交给另一个 Agent 或人工审查时，可以用下方记录绑定待测文件的版本或内容哈希，并在审查前与当前文件比较；对不上就针对当前版本重跑测试。示例中的三个用例分别落在门槛下一戈比、恰好达到门槛和门槛上一戈比，能揭示这个边界错误，但不能证明所有有效金额或整个结账流程都已测试。</p>

<p lang="en">When handing results to another agent or a human reviewer, use the record below to associate the results with the tested file’s revision or content hash and compare it with the current file before review. If they differ, rerun the tests against the current version. The example’s three cases sit one kopeck below, exactly at, and one kopeck above the threshold. They expose this boundary error, but do not establish coverage of every valid amount or the whole checkout flow.</p>
