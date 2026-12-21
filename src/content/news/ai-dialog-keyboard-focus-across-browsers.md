---
category: "coding"
summaryEn: "A generated booking dialog passed a focus check in Firefox but reported BODY after a Tab press in Chrome. Use the author’s four checks to inspect keyboard behavior across target browsers."
summaryZh: "同一份生成的预约弹窗在 Firefox 通过焦点检查，在 Chrome 按 Tab 后却报告 BODY。用作者的四项检查验收目标浏览器中的键盘行为。"
tags: ["accessibility", "browser-testing", "ai-generated-code"]
titleEn: "A generated dialog passed in Firefox but lost document focus in Chrome"
titleZh: "生成的弹窗在 Firefox 通过检查，在 Chrome 却丢失文档焦点"
blocks: [{"kind": "notice", "text": {"en": "These checks are based on Raju Dandigam’s published comparison; the supplied record does not include a pinned Gemini backend version or a complete test procedure.", "zh": "这些检查整理自 Raju Dandigam 发表的对比；所提供的记录没有固定的 Gemini 后端版本，也没有完整测试流程。"}, "title": {"en": "Scope", "zh": "适用范围"}}, {"items": [{"en": "Open the dialog and check that the safe Cancel action receives focus.", "zh": "打开弹窗，检查初始焦点是否落在安全的“取消”操作上。"}, {"en": "Press Tab twice and Shift-Tab twice, checking after each press that the active element remains inside the dialog.", "zh": "分别按两次 Tab 和两次 Shift-Tab，每次都检查当前活动元素是否仍在弹窗内。"}, {"en": "Press Escape and check that the dialog closes and focus returns to its trigger.", "zh": "按 Escape，检查弹窗是否关闭，以及焦点是否回到触发按钮。"}], "kind": "steps", "title": {"en": "Keyboard checks", "zh": "键盘检查"}}]
type: "tutorials"
version: "Gemini web Auto mode; backend revision unspecified"
verified: "2026-12-21"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-21T08:07:35+08:00"
sources: [{"title": "Can Modern Web Guidance Improve a Booking Dialog?", "url": "https://dev.to/gde/can-modern-web-guidance-improve-a-booking-dialog-5947"}]
---
<p lang="zh-CN">同一份 AI 生成的预约确认弹窗，在 Firefox 通过了一项键盘焦点检查，在 Chrome 中第二次按 Tab 后，<code>document.activeElement</code> 却显示为 <code>BODY</code>。Raju Dandigam 在一项小规模资料对比中记录了这个差异：弹窗在 Chrome 中仍能把初始焦点放在“取消”上、响应 Escape，并在关闭后把焦点还给触发按钮。</p>

<p lang="en">The same AI-generated booking confirmation dialog passed a keyboard focus check in Firefox, but after the second Tab press in Chrome, <code>document.activeElement</code> reported <code>BODY</code>. Raju Dandigam recorded the difference in a small comparison: in Chrome, the dialog still initially focused Cancel, responded to Escape, and returned focus to its trigger when closed.</p>

<p lang="zh-CN">验收时，可以在弹窗外放一个可聚焦控件，再分别在目标浏览器中检查初始焦点、Tab 与 Shift-Tab、Escape 和关闭后的焦点返回。外部控件有助于区分焦点到了页面上的另一个实际操作，还是浏览器报告了文档主体。作者提醒，这项严格检查只观察文档焦点，无法判断焦点是否进入了浏览器自身的界面。</p>

<p lang="en">For acceptance testing, place a focusable control outside the dialog and check initial focus, Tab and Shift-Tab, Escape, and focus restoration in each target browser. The outside control helps distinguish focus reaching another real action on the page from the browser reporting the document body. Dandigam notes that this strict check observes document focus; it cannot establish where focus went within the browser’s own interface.</p>

<p lang="zh-CN">作者在新的 Gemini 网页对话中使用 Auto 模式；加入官方弹窗指导的提示词与对照提示词保持同一任务和检查条件。由于样本小，且界面没有提供固定的后端版本，这个结果适合作为跨浏览器验收的提醒，不能推广为对模型或指导文档整体效果的结论。<a href="https://dev.to/gde/can-modern-web-guidance-improve-a-booking-dialog-5947">阅读作者的原始记录</a>。</p>

<p lang="en">Dandigam used fresh Gemini web chats in Auto mode, keeping the task and checks fixed while adding official dialog guidance to the guided prompts. The sample was small and the interface did not expose a pinned backend version, so the result is a prompt to test across browsers, not a general finding about the model or the guidance. <a href="https://dev.to/gde/can-modern-web-guidance-improve-a-booking-dialog-5947">Read the original account</a>.</p>
