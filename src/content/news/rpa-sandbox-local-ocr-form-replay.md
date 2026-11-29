---
category: "coding"
summaryEn: "A form is a candidate for recorded replay when the actions stay predictable and on-screen text confirms each key stage. A copyable template shows how to plan runtime inputs, OCR checkpoints, and the handoff if a check fails."
summaryZh: "操作顺序固定、关键阶段有文字确认的表单，适合考虑录制回放。可复制模板展示了怎样填写运行时输入、设置本地 OCR 检查点，以及检查失败时如何交接。"
tags: ["rpa", "ocr", "vnc", "mcp", "robot-framework"]
titleEn: "When can you replay a form without a vision model on every click?"
titleZh: "每天填同一张表，什么时候可以录一次、反复回放？"
blocks: [{"kind": "notice", "text": {"en": "Copy this worksheet and replace the sample row and expected text with values from your own form.", "zh": "复制这张工作表，把示例数据和预期文字替换成自己表单里的内容。"}, "title": {"en": "Using the template", "zh": "怎么用这份模板"}}, {"code": "运行时输入（虚构的一行当日数据） / Runtime input (one fictional row for the day)\n  日期 2026-11-29｜物品 笔记本｜数量 3\n  Date 2026-11-29 | Item Notebook | Quantity 3\n\n打开页面 / Open the page\n  预期表单标题「每日物品登记」\n  Expected form title “Daily Item Log”\n\n填写并提交 / Fill in and submit\n  填入当日数据，提交后检查是否出现「已保存」。\n  Enter the day’s data, submit, and check for “Saved”.\n\nOCR 检查失败 / OCR check fails\n  将失败阶段（打开页面或提交后检查）和当时的屏幕画面交给 Agent 或人工处理。\n  Hand the failed stage (opening the page or checking after submission) and the current screen to an agent or a human operator.", "file": "", "kind": "code", "language": "text", "title": {"en": "Daily form replay template based on Seo’s write-up", "zh": "每日表单回放模板（依据 Seo 的说明整理）"}}]
type: "workflows"
version: "RPA Sandbox workflow described on 2026-11-29"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-11-29T16:01:55+08:00"
sources: [{"title": "Cutting AI Computer-Use Tokens to Zero: Record Once over VNC, Replay via MCP with Local OCR", "url": "https://dev.to/seong_hunseo_da4a6f0cb6e/cutting-ai-computer-use-tokens-to-zero-record-once-over-vnc-replay-via-mcp-with-local-ocr-4bpm"}]
---
<p lang="zh-CN">每天填同一张表，可以把日期、物品和数量作为运行时输入，把固定的鼠标和键盘动作录下来。RPA Sandbox 作者 Seong Hun Seo 介绍的做法是通过 VNC 或 noVNC 录制操作，再保存为可查看的 Python 回放代码和分阶段的 Robot Framework 套件。下面的模板依据他的说明整理，用一条虚构的物品登记记录演示如何规划输入、检查点和失败交接。</p>

<p lang="en">If you fill out the same form every day, you can pass in the date, item, and quantity at runtime and record the mouse and keyboard actions that stay the same. RPA Sandbox creator Seong Hun Seo describes recording those actions over VNC or noVNC and saving them as inspectable Python replay code and staged Robot Framework suites. The template draws on his write-up and uses a fictional item log entry to illustrate the inputs, checkpoints, and failure handoff.</p>

<p lang="zh-CN">判断一张表值不值得录，先看两个条件。换一批输入后，你还能按同样的顺序操作吗？每个关键阶段结束时，屏幕上有没有足以确认结果的文字？「保存」按钮在提交前后都可能出现，「已保存」这样的结果提示更适合做检查点。字段顺序常变，或完成状态只靠图标显示时，这套回放和文字检查就需要更多人工照看。</p>

<p lang="en">Two questions help you decide whether a form is worth recording. Can you take the same actions in the same order with a different set of entries? Does each key stage end with text that tells you what happened? A Save button can appear both before and after submission, so a confirmation such as “Saved” is a better checkpoint. Expect more manual oversight if fields often move or the app signals completion only with an icon.</p>

<p lang="zh-CN">按 Seo 的说明，正常回放由本地 OCR 检查画面，无需调用外部视觉 API。检查失败时，MCP 会返回失败阶段和当时的画面，供 Agent 判断下一步，也可以由人通过 noVNC 接手。本文依据作者说明整理，本站未运行项目。界面变化后的回放成功率仍待验证。<a href="https://dev.to/seong_hunseo_da4a6f0cb6e/cutting-ai-computer-use-tokens-to-zero-record-once-over-vnc-replay-via-mcp-with-local-ocr-4bpm">作者原文</a></p>

<p lang="en">According to Seo, local OCR checks the screen during routine replay without calling an external vision API. If a check fails, MCP returns the failed stage and the current screen so an agent can decide what to do next. A human can also take over through noVNC. This article draws on Seo’s write-up, and we did not run the project. Replay reliability after interface changes remains unverified. <a href="https://dev.to/seong_hunseo_da4a6f0cb6e/cutting-ai-computer-use-tokens-to-zero-record-once-over-vnc-replay-via-mcp-with-local-ocr-4bpm">Original write-up</a></p>
