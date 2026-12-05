---
category: "coding"
summaryEn: "A later refresh can hide a premature success message. Capture the event ID, revision, and visible title at completion, and check the tool receipt separately."
summaryZh: "后台刷新可能掩盖 Agent 过早报完成的问题。在完成时记录事件 ID、修订号和可见标题，再单独校验工具回执。"
tags: ["agents", "typescript", "ui-testing", "tool-calls"]
titleEn: "Check the UI when the agent says the rename is done"
titleZh: "Agent 报告改名完成时，测一下界面上的标题"
blocks: [{"kind": "notice", "text": {"en": "Retain the tool receipt and the snapshot taken at completion. If a later refresh changes the view, save a second snapshot to show when the expected state became visible.", "zh": "保留工具回执和完成时的快照。如果后台刷新随后改变了界面，再留一份快照，记录预期状态何时出现。"}, "title": {"en": "Evidence to keep when the test fails", "zh": "测试失败时保留什么"}}]
type: "workflows"
version: "TypeScript event-rename example for completion-time UI checks"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-06T00:01:55+08:00"
sources: [{"title": "A Successful Tool Call Can Still Miss the UI Deadline", "url": "https://dev.to/gde/a-successful-tool-call-can-still-miss-the-ui-deadline-2nob"}]
---
<p lang="zh-CN">Agent 报告日历事件已改名时，页面可能还显示旧标题。后台刷新一到，标题就变对了，只检查最终页面的测试也会通过。如果产品承诺用户在操作完成时就能看到新标题，断言就该落在 Agent 报告完成的那一刻。</p>

<p lang="en">When an agent reports that it has renamed a calendar event, the page may still show the old title. A background refresh can bring the title up to date and make a test that checks only the final page pass. If the product promises that users will see the new title when the operation completes, assert what the UI shows at the moment the agent reports completion.</p>

<p lang="zh-CN">在 Raju Dandigam 的 TypeScript 示例里，预期快照包含事件 ID <code>event-lab</code>、修订号 <code>8</code> 和标题 <code>Winter meetup</code>。执行前，根据改名请求确定目标事件和新标题，再根据已知的旧状态及文档约定的更新规则推导预期修订号。事件 ID 能排除碰巧同名的另一条记录，修订号能识别标题碰巧相同的旧版本。</p>

<p lang="en">In Raju Dandigam’s TypeScript example, the expected snapshot contains event ID <code>event-lab</code>, revision <code>8</code>, and title <code>Winter meetup</code>. Before running the operation, take the target event and new title from the rename request. Derive the expected revision from the known prior state and the documented update rules. The ID rules out a different event with the same title, and the revision catches an older version whose title happens to match.</p>

<p lang="zh-CN">把工具回执和界面状态写成两条断言。先按工具接口的约定校验回执，再在完成信号发出时捕获界面状态，用同一份快照比对三项预期值。把后台刷新留到取样之后，就能覆盖「回执成功、完成时仍显示旧标题」的场景。这套做法来自 Dandigam 的 TypeScript 示例。<a href="https://dev.to/gde/a-successful-tool-call-can-still-miss-the-ui-deadline-2nob">原文与示例说明</a></p>

<p lang="en">Write separate assertions for the tool receipt and the UI state. Check the receipt against the tool’s contract, then capture the view at the completion signal and compare all three expected values against that snapshot. In the test, hold the background refresh until after capture to cover the case where the receipt reports success while the UI still shows the old title at completion. This workflow is based on Dandigam’s TypeScript example. <a href="https://dev.to/gde/a-successful-tool-call-can-still-miss-the-ui-deadline-2nob">Original write-up and example</a></p>
