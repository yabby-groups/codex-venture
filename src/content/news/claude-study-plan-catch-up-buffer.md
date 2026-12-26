---
category: "coding"
summaryEn: "Reserve a catch-up slot, set a capacity limit, and ask Claude to propose changes only to missed units before you approve them."
summaryZh: "预留补课时段、设定容量上限，再让 Claude 只提出漏读单元的调整，保存前由自己检查。"
tags: ["claude"]
titleEn: "Use a catch-up buffer to repair a study plan with Claude"
titleZh: "漏读几天后，让 Claude 只调整欠下的学习单元"
blocks: [{"kind": "notice", "text": {"en": "Example plan rows: Unit 4 | Tuesday | missed | moved to: blank; Unit 5 | Thursday | missed | moved to: blank. Prompt: “Read my rules and plan. I missed Units 4 and 5. Keep all other dates unchanged. Schedule no more than one unit per weekday and no more than two catch-up units on Saturday. Show the changed rows, including each unit’s original date and proposed catch-up date. If the units do not fit, explain the conflict and suggest optional material to drop. Wait for my approval before saving.”", "zh": "计划行示例：单元 4｜周二｜漏读｜调整至：空；单元 5｜周四｜漏读｜调整至：空。提示词：“读取我的规则和计划。我漏读了单元 4 和单元 5。其他日期保持不变；平日每天最多一个单元，周六最多补两个单元。请展示变更行，包括每个单元的原日期和拟补课日期。如果排不下，请说明冲突并提出可以删减的选读内容。等我审核同意后再保存。”"}, "title": {"en": "Example rows and prompt", "zh": "计划行与提示词示例"}}]
type: "workflows"
version: "Based on BBT’s December 26, 2026 article"
verified: "2026-12-26"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-26T20:07:35+08:00"
sources: [{"title": "考證照的讀書計畫為什麼第二週就垮掉，又該怎麼用 Claude 和 osFoundry 修好", "url": "https://dev.to/bbt-zh/kao-zheng-zhao-de-du-shu-ji-hua-wei-shi-mo-di-er-zhou-jiu-kua-diao-you-gai-zen-mo-yong-claude-he-osfoundry-xiu-hao-4gje"}]
---
<p lang="zh-CN">漏读了两天，不必把后面所有日期重排：先给欠下的单元找一个预留的补课时段，其他安排保持原样。BBT 在一篇备考计划文章中，用虚构的 20 单元园艺设计课程演示了这个做法：平日每天读一个单元，周六留作缓冲，最多补两个单元。</p>

<p lang="en">Missing two study days does not mean moving every date on the calendar. Give the missed units a reserved catch-up slot and leave the rest of the plan alone. In <a href="https://dev.to/bbt-zh/kao-zheng-zhao-de-du-shu-ji-hua-wei-shi-mo-di-er-zhou-jiu-kua-diao-you-gai-zen-mo-yong-claude-he-osfoundry-xiu-hao-4gje">a study-planning article</a>, BBT illustrates the idea with a fictional 20-unit garden design course: one unit per weekday, with Saturday reserved for up to two catch-up units.</p>

<p lang="zh-CN">开始前，依据考试官方范围把单元标为必读或选读，并写下每天和补课日的容量。让 Claude 读取规则与计划后，只为漏读单元提出新日期，先展示变更的行，再由你检查并决定是否保存。如果缓冲日装不下，就让它指出冲突和可能删减的选读内容；不要让它默默把欠下的任务塞进已经排满的日子。这个方法也可以用纸笔操作。</p>

<p lang="en">Before you start, use the official exam scope to label units as essential or optional, and set capacity limits for regular and catch-up days. Ask Claude to read those rules and the plan, propose new dates only for missed units, and show the changed rows for your review before saving. If the buffer cannot hold everything, ask it to identify the conflict and optional material you could drop. The same method also works on paper.</p>

<p lang="zh-CN">BBT 的<a href="https://dev.to/bbt-zh/kao-zheng-zhao-de-du-shu-ji-hua-wei-shi-mo-di-er-zhou-jiu-kua-diao-you-gai-zen-mo-yong-claude-he-osfoundry-xiu-hao-4gje">示例</a>把计划放在 osFoundry 笔记中，并通过连接器交给 Claude 处理。作者指出，连接器列出笔记附件时只能取得文件名和基本信息，不能读取 PDF 内容；如果希望 Claude 根据 PDF 出题，需要直接在对话中提供内容。这是基于作者说明整理的工作流，本文没有实际运行连接器。</p>

<p lang="en">BBT’s example keeps the plan in an osFoundry note and uses a connector to let Claude work with it. The author notes that listing attachments through the connector returns filenames and basic information, not PDF contents; to make questions from a PDF, provide its contents directly in the conversation. This workflow is based on the author’s description; we did not run the connector.</p>
