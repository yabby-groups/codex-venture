---
category: "coding"
summaryEn: "Factory Factory proposes separate Git workspaces for Claude Code and Codex, with an author-described workflow for starting agents from issues and watching CI."
summaryZh: "Factory Factory 用独立 Git 工作区组织 Claude Code 和 Codex 的并行任务；作者还介绍了从 issue 启动 agent 和监看 CI 的设计。"
tags: ["claude-code", "codex", "git-worktree"]
titleEn: "Factory Factory gives parallel coding agents separate Git workspaces"
titleZh: "Factory Factory 让并行编码助手各用一个 Git 工作区"
type: "insights"
version: "README，2026-12-15 核查"
verified: "2026-12-15"
status: "current"
tested: false
editorial: {"score": 63, "tier": "standard", "audience": "core"}
published: "2026-12-15T08:10:21+08:00"
sources: [{"title": "Show HN: Factory Factory, open-source alternative to Codex App for Claude", "url": "https://github.com/purplefish-ai/factory-factory"}]
---
<p lang="zh-CN">多个编码助手同时修改项目时，Factory Factory 的做法是让 Claude Code 和 Codex 各自在隔离的 Git 工作区里运行。Git worktree 可以让同一仓库拥有多个工作目录，方便把并行任务分开处理。</p>

<p lang="en">When coding assistants work on a project at the same time, Factory Factory gives Claude Code and Codex isolated Git workspaces. Git worktrees provide separate working directories for the same repository, making it easier to keep parallel tasks apart.</p>

<p lang="zh-CN">项目作者介绍，工具还设计了从 GitHub issue 启动 agent 的流程，以及监看 CI 中的审查意见和构建失败并自动尝试修复的模式。README 提供了全局安装 CLI 的方式；项目采用 MIT 许可证。以上是项目资料介绍，编辑部未运行验证，也无法据此判断自动修复的可靠性。<a href="https://github.com/purplefish-ai/factory-factory">查看 Factory Factory 项目</a>。</p>

<p lang="en">The project author also describes a workflow for starting an agent from a GitHub issue and a mode that watches CI review comments and build failures and attempts fixes automatically. The README provides a way to install the CLI globally, and the project is MIT licensed. These details come from the project materials; we have not run the tool or verified the reliability of its automatic fixes. <a href="https://github.com/purplefish-ai/factory-factory">Explore Factory Factory</a>.</p>
