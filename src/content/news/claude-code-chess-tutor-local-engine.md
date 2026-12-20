---
category: "coding"
summaryEn: "Chess Tutor uses a local MCP server and Stockfish to give Claude a board state and engine analysis for chess coaching."
summaryZh: "Chess Tutor 用本地 MCP 服务器保存棋局、调用 Stockfish 分析，再让 Claude 解释走法与失误。"
tags: ["claude-code", "mcp", "stockfish"]
titleEn: "A chess tutor gives Claude the board and Stockfish's analysis"
titleZh: "这位国际象棋教练把棋盘和引擎分析交给本地程序"
type: "insights"
version: "项目 README，核实于 2026-12-20"
verified: "2026-12-20"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-20T16:05:00+08:00"
sources: [{"title": "Show HN: Claude Code Chess Tutor", "url": "https://github.com/atomic14/chess-tutor"}]
---
<p lang="zh-CN">下棋时，让程序记住棋局、让棋力引擎计算，再由 Claude 解释走法：<a href="https://github.com/atomic14/chess-tutor">Chess Tutor</a> 的 README 描述了这样一种本地教练。项目的 MCP 服务器维护棋局状态、运行 Stockfish 分析并提供棋盘；Claude 通过工具读取局面，无须自行在对话中追踪整个棋盘。</p>

<p lang="en"><a href="https://github.com/atomic14/chess-tutor">Chess Tutor</a> assigns the board state to software, calculation to a chess engine, and explanations to Claude. Its README describes a local MCP server that maintains the game state, runs Stockfish analysis, and serves the board. Claude reads the position through tools instead of having to track the whole board in conversation.</p>

<p lang="zh-CN">按照项目说明，教练可以只在失误时发言；出现失误或严重错误后，对手会等待，玩家可以听取解释、悔棋或继续。运行需要 Node.js 22 或更新版本以及 Stockfish。项目采用 MIT 许可证；这些功能来自 README，本刊尚未运行验证。</p>

<p lang="en">According to the project, the coach can speak only when a player makes a mistake. After an inaccuracy or blunder, the opponent waits while the player considers the explanation and chooses whether to take the move back or continue. The project requires Node.js 22 or later and Stockfish, and is MIT licensed. These features are described in the README; we have not run them.</p>
