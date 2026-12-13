---
category: "coding"
summaryEn: "Leo Stehlik’s release dashboard demo turns UI feedback into a check you can repeat on desktop and phone. Can you find the blocked release, its owner, and what it’s waiting for?"
summaryZh: "Leo Stehlik 用同一份发布数据对比两个界面，把前端评审变成三个能验收的问题。哪项发布被卡住、谁负责、还缺什么？"
tags: ["no-slop-ui", "frontend", "design-review"]
titleEn: "The blocked release was on card five in an eight-card dashboard"
titleZh: "发布看板铺了八张卡片，被卡住的那一项排在第五张"
type: "stories"
version: "No Slop UI release-dashboard demo"
verified: "2026-12-13"
status: "current"
tested: false
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-12-13T16:04:36+08:00"
sources: [{"title": "Show HN: No Slop UI", "url": "https://no-slop-ui.dev/"}]
---
<p lang="zh-CN">在 Leo Stehlik 的发布看板初稿里，八条发布记录中只有一条被卡住。用 1280 × 800 的桌面视口打开，首屏只有三张完整卡片，目标排在第五张。改稿把状态和负责人摆在一起，桌面还能直接看到安全团队需要什么。手机上可以点开该行看详情。<a href="https://no-slop-ui.dev/">No Slop UI 前后对照</a></p>

<p lang="en">In Leo Stehlik’s first draft of a release dashboard, one of eight releases is blocked. At 1280 × 800, the page shows three full cards before you scroll. The blocked release is fifth. His redesign puts the status beside the owner and shows what Security needs on desktop. On a phone, tapping the row reveals the details. <a href="https://no-slop-ui.dev/">No Slop UI’s before-and-after demo</a></p>

<p lang="zh-CN">Stehlik 说，他换项目或换编码助手时，总要重新提一遍类似的反馈，于是把这些要求写进了 No Slop UI。这个例子先确定用户要回答的问题，再看哪些信息应该直接出现在页面上。前后两版共用八条记录，读者可以沿同一条查找路径比较两版。这个演示的范围是这张看板。</p>

<p lang="en">Stehlik says he kept giving the same feedback whenever he switched projects or coding agents, so he wrote those requests into No Slop UI. The demo starts with a question the user needs to answer, then shows which information earns a place on the page. Both versions use the same eight records, so you can follow the same lookup in each. The example covers this dashboard.</p>

<p lang="zh-CN">评审自己的初稿时，可以先让编码助手在现有界面里找出哪项发布被卡住、谁负责、还缺什么，再让它做能把答案露出来的最小改动。保留已有筛选，用同一份数据分别查看 1280 × 800 和 390 × 820 两个视口。桌面检查能否直接找到答案，手机检查状态和负责人是否相邻、详情是否点得到。原页面提供了无需安装即可试用的提示词。<a href="https://no-slop-ui.dev/">原始提示词</a></p>

<p lang="en">For your own draft, ask the coding agent to locate the blocked release, its owner, and what’s holding it up in the current UI. Then ask for the smallest change that surfaces those answers. Keep the filters and use the same data at 1280 × 800 and 390 × 820. Check whether the answer is visible on desktop and whether the phone layout keeps status and owner together with details a tap away. Stehlik’s page has a prompt you can try without installing the skill. <a href="https://no-slop-ui.dev/">Original prompt</a></p>
