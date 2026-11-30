---
category: "open-source"
summaryEn: "The macOS panel groups running sessions and those waiting for input or approval in one view. Closing a browser tab leaves the sessions running in tmux."
summaryZh: "这个面向 macOS 的面板把运行中、等输入和等审批的会话放到同一张列表里。关闭浏览器标签页后，会话仍留在 tmux 里。"
tags: ["claude-code", "tmux", "macos"]
titleEn: "wrkpanel shows which Claude Code session is waiting for approval"
titleZh: "哪路 Claude Code 在等审批？wrkpanel 把状态放进浏览器"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-11-30T13:35:38+08:00"
sources: [{"title": "svamja/wrkpanel", "url": "https://github.com/svamja/wrkpanel"}]
---
<p lang="zh-CN">在 Mac 上同时跑几个 Claude Code 会话时，wrkpanel 的浏览器列表会标出哪些会话仍在运行、哪些在等输入、哪些在等审批。看到需要处理的会话，可以从列表打开它原来的终端。按项目 README 的说明，会话由 tmux 承载，关掉浏览器标签页或重启面板后仍会继续运行。</p>

<p lang="en">When several Claude Code sessions are running on a Mac, wrkpanel’s browser list shows which are working, waiting for input, or waiting for approval. You can open the original terminal for any session that needs attention. According to the project README, tmux keeps sessions running when you close a browser tab or restart the panel.</p>

<p lang="zh-CN">Sanjay Vamja 的项目采用 MIT 许可证，面向 macOS，需要 Node.js 22.13 或更新版本。Linux 支持仍处于实验阶段。README 记录的测试版本是 Claude Code 2.1.332。面板依赖审批事件和会话记录格式等非稳定接口，升级 Claude Code 后，值得先确认状态识别是否正常。本文依据项目文档，未运行软件。<a href="https://github.com/svamja/wrkpanel">项目仓库</a></p>

<p lang="en">Sanjay Vamja’s MIT-licensed project targets macOS and requires Node.js 22.13 or later. Linux support is experimental. The README lists Claude Code 2.1.332 as the tested version. The panel relies on unstable interfaces, including approval events and the transcript format, so check whether it still recognizes session states after upgrading Claude Code. This report is based on the project documentation, without a hands-on test. <a href="https://github.com/svamja/wrkpanel">Project repository</a></p>
