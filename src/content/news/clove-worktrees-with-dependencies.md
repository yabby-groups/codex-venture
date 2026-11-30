---
category: "open-source"
summaryEn: "Clove carries ignored files into a new Git worktree, letting a second coding agent reuse installed dependencies. Check what local configuration comes along."
summaryZh: "clove 会把 Git 忽略的文件带入新工作树，第二个编码 Agent 可以复用装好的依赖。选源目录时，也要留意会一起带过去的本地配置。"
tags: ["git", "worktrees", "coding-agents"]
titleEn: "Clove brings your installed node_modules into a second worktree"
titleZh: "clove 给第二个 worktree 带上装好的 node_modules"
type: "open-source"
version: "Project README and MIT license reviewed 2026-11-30"
verified: "2026-11-30"
status: "current"
tested: false
project: "7248814bbeeebcc2ea1a64bbc331b8174f2affb10324083a426ba4ef77b24b60"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-11-30T10:04:47+08:00"
sources: [{"title": "pierre-borckmans/clove", "url": "https://github.com/pierre-borckmans/clove"}]
---
<p lang="zh-CN">给第二个编码 Agent 开 Git worktree 时，Pierre Borckmans 的 clove 可以把现有目录里装好的 node_modules 一起带过去。项目 README 说，开发环境和其他被 Git 忽略的文件也会随新工作树带入。两个 Agent 并行修改同一个 JavaScript 项目时，这能省掉在新目录里重复安装依赖的步骤。</p>

<p lang="en">When you open a Git worktree for a second coding agent, Pierre Borckmans’s clove can carry over the node_modules directory you already installed. The project README says the development environment and other files ignored by Git come along too. If two agents are working on the same JavaScript project, that can save a second dependency install.</p>

<p lang="zh-CN">决定复用哪个目录前，可以先看看里面有哪些被忽略的本地配置。如果源目录含有带凭据的 .env 文件，就要把它也算进新工作树可能带入的内容。README 将准备工作树的时间描述为约一秒，这个数字来自项目方。CLI 和终端界面支持 macOS 与 Linux，桌面版面向 macOS。<a href="https://github.com/pierre-borckmans/clove">clove 项目仓库</a></p>

<p lang="en">Before choosing a source directory, check which local configuration files Git ignores. If the directory contains an .env file with credentials, count it among the files the new worktree may inherit. The project reports a setup time of about one second. The CLI and terminal UI support macOS and Linux, and the desktop app is for macOS. <a href="https://github.com/pierre-borckmans/clove">clove repository</a></p>
