---
category: "agents"
summaryEn: "Kapelle brings several coding agents into one terminal while keeping each agent’s files and branch separate for review and merge."
summaryZh: "Kapelle 把 Claude Code、Copilot 等会话收进一个终端，让每个 Agent 在独立目录和分支里改代码。"
tags: ["kapelle", "coding-agents", "git-worktree"]
titleEn: "Kapelle shares a terminal across coding agents and gives each its own branch"
titleZh: "Kapelle 把多个编码 Agent 放进一个终端，改动各走各的分支"
type: "insights"
version: "Node 24+, Git 2.36+, macOS or Linux including WSL"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-06T16:03:44+08:00"
sources: [{"title": "Show HN: Kapelle – Terminal chat room for your agents", "url": "https://github.com/EdwardLiuyc/kapelle"}]
---
<p lang="zh-CN">让 Claude Code 和 Copilot 同时改一个仓库时，Kapelle 把两个会话放进同一个终端界面，同时给每个 Agent 分配独立分支和 Git worktree，也就是各自的检出目录。两边的文件改动留在各自目录里，人可以按分支查看，再决定何时合并。</p>

<p lang="en">When Claude Code and Copilot are both working on a repository, Kapelle puts their conversations in one terminal interface and assigns each agent a branch and a Git worktree, its own checked-out directory. Their edits stay in separate directories, so you can inspect each branch and decide when to merge it.</p>

<p lang="zh-CN">Yongchuan Liu 的项目文档还列出了 pi 和 OpenCode。各 Agent 自行登录，你可以在终端里回应权限请求。文档称，关闭终端后，后台进程仍保留会话和历史。准备试用时，先核对 Node 24+、Git 2.36+，以及 macOS 或 Linux 环境。WSL 按 Linux 计。本文依据项目文档，未运行验证多会话行为。<a href="https://github.com/EdwardLiuyc/kapelle">项目仓库</a></p>

<p lang="en">Yongchuan Liu’s project docs also list pi and OpenCode. Each agent handles its own sign-in, and you can respond to permission requests in the terminal. The docs say a background process retains the sessions and history after the terminal closes. The requirements are Node 24 or later, Git 2.36 or later, and macOS or Linux, with WSL counted as Linux. We reviewed the documentation without running multiple sessions. <a href="https://github.com/EdwardLiuyc/kapelle">Project repository</a></p>
