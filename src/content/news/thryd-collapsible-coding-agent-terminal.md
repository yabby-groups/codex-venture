---
category: "coding"
summaryEn: "Thryd launches the coding CLI you already use and folds its output into an expandable conversation, so you can reopen the command output you want to check."
summaryZh: "Thryd 启动你已安装的编码 CLI，把会话输出折叠起来，方便回看时展开要核对的命令记录。"
tags: ["thryd", "coding-agents", "terminal"]
titleEn: "Thryd folds agent logs so you can get back to the test output"
titleZh: "Thryd 折起 Agent 的终端输出，回查测试少翻几屏"
type: "insights"
version: "Node.js 20+, README verified 2026-12-11"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-11T20:03:38+08:00"
sources: [{"title": "Show HN: Thryd – Collapsible Conversation TUI for Claude Code, OpenCode, Pi, Agy", "url": "https://github.com/mrsachindixit/thryd"}]
---
<p lang="zh-CN">Agent 跑完修复后，如果你只想确认测试有没有通过，往上翻终端时还得经过一串文件读取和中间改动。Thryd 的 README 描述了一种可折叠的终端视图：先收起过程输出，回看任务进展，看到需要核对的地方再展开细节。比如 Agent 在最终回复里说测试通过，你可以展开相关命令的输出，核对实际跑了什么。</p>

<p lang="en">When an agent finishes a fix, finding out whether the tests passed can mean scrolling back through file reads and intermediate edits. Thryd’s README describes a collapsible terminal view that lets you skim the session with those details folded away, then open the part you need. If the agent’s final reply says the tests passed, you can expand the relevant command output and check what actually ran.</p>

<p lang="zh-CN">Thryd 从会话启动时接管显示。按项目文档，你先启动 Thryd，由它拉起机器上已安装的 Claude Code、Pi、OpenCode 或 Antigravity CLI。可以显式指定所用的 CLI，也可以让它自动检测。项目采用 MIT 许可证，README 标注需要 Node.js 20 或更高版本。本篇依据项目文档，未运行工具。<a href="https://github.com/mrsachindixit/thryd">Thryd 项目仓库</a></p>

<p lang="en">Thryd takes over the display when you start a session. According to the project docs, you launch Thryd and it starts your already-installed Claude Code, Pi, OpenCode, or Antigravity CLI. You can choose the CLI yourself or let Thryd detect it. The project is MIT-licensed and lists Node.js 20 or later as a requirement. This article is based on the project documentation. We did not run the tool. <a href="https://github.com/mrsachindixit/thryd">Thryd repository</a></p>
