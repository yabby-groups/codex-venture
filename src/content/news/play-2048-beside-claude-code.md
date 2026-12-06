---
category: "coding"
summaryEn: "Play puts eight games beside the Claude Code chat. Check the version for arrow-key support, and save the 2048 hint for when you want to spend model usage on it."
summaryZh: "Play 在 Claude Code 聊天旁放了八款小游戏。能否用方向键取决于版本，2048 的可选提示则会计入会话用量。"
tags: ["claude-code", "playmod", "2048"]
titleEn: "Play 2048 beside Claude Code while the tests run"
titleZh: "等 Claude Code 跑测试，可以在旁边打一局 2048"
type: "insights"
version: "Claude Code 2.1.333 or later"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-06T16:03:44+08:00"
sources: [{"title": "Show HN: Play – games beside Claude Code while it works", "url": "https://github.com/focks/playmod"}]
---
<p lang="zh-CN">等 Claude Code 跑测试时，可以在聊天旁边开一局 2048。focks 的 Play 把八款小游戏放在同一个侧栏里，还包括俄罗斯方块、贪吃蛇和数独。仓库要求 Claude Code 2.1.333 或更新版本，并点名 2.1.330 缺少游戏所需的方向键事件。</p>

<p lang="en">While Claude Code runs the tests, you can open a game of 2048 beside the chat. Play, from focks, puts eight small games in that pane, including Tetris, Snake, and Sudoku. The repository requires Claude Code 2.1.333 or later and specifically notes that 2.1.330 lacks the arrow-key events the games need.</p>

<p lang="zh-CN">2048 的提示按钮有一笔额外用量。按项目文档，点下去会把棋盘、合法走法和每种走法的结果发给 Claude，计入当前会话的模型用量。README 将这项可选提示列为游戏唯一会联网或调用模型的功能。本文依据仓库文档，未运行验证。<a href="https://github.com/focks/playmod">项目仓库</a></p>

<p lang="en">The hint button in 2048 uses some of the session’s model allowance. According to the project docs, pressing it sends Claude the board, the legal moves, and the outcome of each move. The README identifies this optional hint as the only feature that uses the network or calls the model. We reviewed the repository docs without running the mod. <a href="https://github.com/focks/playmod">Project repository</a></p>
