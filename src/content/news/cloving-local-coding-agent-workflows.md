---
category: "open-source"
summaryEn: "Cloving organizes existing coding agents into local TypeScript workflows with separate worktrees, resumable runs and optional approval points."
summaryZh: "Cloving 用 TypeScript 工作流串联现有编程 Agent，提供独立 worktree、续跑和可选审批节点。"
tags: ["cloving", "coding-agents", "workflows", "git"]
titleEn: "Cloving gives coding agents resumable local workflows and review stops"
titleZh: "Cloving 让编程 Agent 在本地续跑，并在指定节点等待审核"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-28T08:00:14+08:00"
sources: [{"title": "cloving-ai/cloving-ai", "url": "https://github.com/cloving-ai/cloving-ai"}]
---
<p lang="zh-CN"><a href="https://github.com/cloving-ai/cloving-ai">Cloving</a> 让已有的编程 Agent 在独立 Git worktree 和新分支中处理任务，再运行检查，并可在选定的节点停下来等待人工审核。项目 README 描述的目标是把从任务或工单到代码修改的过程组织成可续跑的本地工作流。</p>

<p lang="en"><a href="https://github.com/cloving-ai/cloving-ai">Cloving</a> runs an existing coding agent on a task in a separate Git worktree and new branch, runs checks, and can pause at selected points for human review. Its README describes a local workflow that can resume after a service restart.</p>

<p lang="zh-CN">工作流由 TypeScript 文件定义，可以承担规划、实现、审查或修订等步骤；用户可选择在哪些起草、审查和合并环节要求批准。项目列出的受支持 Agent 包括 Claude Code、Codex 和 Cursor Agent。团队可以把工作流与检查提交到仓库的 .cloving/ 目录，成员各自在电脑上运行，通过 GitHub 的拉取请求、议题和标签协作。项目采用 MIT 许可证；这些能力来自项目文档，尚未经过运行测试。</p>

<p lang="en">Workflows are TypeScript files that can handle steps such as planning, implementation, review and revision. Users choose where to require approval for drafting, review and merging. The project lists Claude Code, Codex and Cursor Agent among its supported agents. Teams can commit workflows and checks to a repository’s .cloving/ directory, run them on individual computers and coordinate through GitHub pull requests, issues and labels. The project uses the MIT license. These capabilities are documented by the project and have not been tested by our editors.</p>
