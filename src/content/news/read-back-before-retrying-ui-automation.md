---
category: "coding"
summaryEn: "A failed automation step may still have changed the app. Check the user-visible result before retrying a submission or message."
summaryZh: "自动化步骤报错时，应用状态可能已经改变。重试提交或发送消息前，先核对用户界面上的结果。"
tags: ["automation", "testing", "browser-agents"]
titleEn: "Read Back the Result Before Retrying a Failed Automation Step"
titleZh: "自动化步骤报错后，先读回结果再重试"
type: "workflows"
version: "Documentation published 2026-12-31"
verified: "2027-01-01"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2027-01-01T00:07:12+08:00"
sources: [{"title": "Why a green step in UI automation is not enough without read-back", "url": "https://dev.to/hanxmone/why-a-green-step-in-ui-automation-is-not-enough-without-read-back-3n4e"}]
---
<p lang="zh-CN">提交表单或发送消息后，即使自动化工具报告失败，操作也可能已经生效。此时先检查用户能看到的目标状态：如果预期的记录或消息已经出现，就记录结果并停止；只有确认状态没有变化时，才考虑重试。这样可以避免一次错误提示引出重复提交。</p>

<p lang="en">After a form submission or message send, an automation tool can report failure even though the action succeeded. First check the resulting state on the surface a user can see: if the intended record or message is already there, record the outcome and stop. Consider retrying only after confirming that the state did not change. This avoids turning an error report into a duplicate submission.</p>

<p lang="zh-CN">Han Chew 在<a href="https://dev.to/hanxmone/why-a-green-step-in-ui-automation-is-not-enough-without-read-back-3n4e">原文</a>中把检查分成三层：动作是否返回且目标元素仍存在、可明确描述的状态变化是否发生、用户界面读回的内容是否符合意图。例如，创建记录时可以先约定要核对的新行及其内容，再执行提交。截图能显示页面上有东西，但不能单独证明显示的是预期结果。</p>

<p lang="en">In <a href="https://dev.to/hanxmone/why-a-green-step-in-ui-automation-is-not-enough-without-read-back-3n4e">the original article</a>, Han Chew separates verification into three layers: whether the action returned and the target still exists, whether a named state change occurred, and whether the content read back from the user interface matches the intent. For example, before creating a record, specify the new row and content to check after submission. A screenshot can show that something is on the page, but it cannot by itself establish that the result is the intended one.</p>
