---
category: "coding"
summaryEn: "Manual Design turns edits to a page copy into a brief for Claude, down to the new alignment and relevant CSS."
summaryZh: "Manual Design 把网页副本里的布局调整整理成逐项说明，把新的对齐关系和对应 CSS 一起交给 Claude。"
tags: ["claude", "web-design", "css"]
titleEn: "Move a button into place, then hand the layout change to Claude"
titleZh: "先把按钮拖到位，再把布局改动交给 Claude"
type: "insights"
version: "Repository documentation reviewed December 2, 2026"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-03T04:01:36+08:00"
sources: [{"title": "Show HN: Manual Design – Edit any live site by hand, then Claude writes the code", "url": "https://github.com/sosayessicaSE/manual-design"}]
---
<p lang="zh-CN">想让按钮和卡片边缘对齐，可以先在网页的可编辑副本里用鼠标摆好。按 Manual Design 的项目文档，编辑器会为每项调整生成说明，包含移动了什么、现在与什么对齐，以及对应的 CSS。它通过 MCP 把这份说明交给 Claude，供后者在你的代码库中实现。<a href="https://github.com/sosayessicaSE/manual-design">项目仓库</a></p>

<p lang="en">If a button should line up with the edge of a card, you can place it there with your mouse in an editable copy of the page. The Manual Design README says the editor prepares a brief for each adjustment, including what moved, what it now lines up with, and the relevant CSS. It hands the brief to Claude over MCP for implementation in your codebase. <a href="https://github.com/sosayessicaSE/manual-design">Project repository</a></p>

<p lang="zh-CN">收到代码改动后，可以分别在窄屏和宽屏检查按钮是否仍按预期对齐。项目也描述了摄像头手势输入，仓库演示里的手势数据是模拟的。本文依据 README 和演示说明，未运行编辑器或验证生成的布局。项目按 AGPL-3.0-only 授权。</p>

<p lang="en">Once you have a code change, check the alignment at both narrow and wide viewport widths. The project also describes webcam gesture input, and the repository demo uses simulated hand data. This write-up draws on the README and demo notes, without running the editor or checking a generated layout. The project is licensed under AGPL-3.0-only.</p>
