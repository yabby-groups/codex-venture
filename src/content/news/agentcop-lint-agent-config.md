---
category: "coding"
summaryEn: "Scan a repository for config issues such as misspelled fields and tool names, then decide whether to add the check to your pre-commit hooks."
summaryZh: "先扫描仓库，看看能否查出字段名、工具名之类的配置错误，再决定要不要把检查加进提交钩子。"
tags: ["agentcop", "linting", "agent-configuration"]
titleEn: "Lint agent config before committing it with agentcop"
titleZh: "用 agentcop 在提交前检查 Agent 配置"
type: "insights"
version: "README checked on 2026-12-10, with v0.2.0 in the pre-commit example"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-11T00:03:03+08:00"
sources: [{"title": "Agentcop – a linter for Claude.md, AGENTS.md, agent skills and MCP config", "url": "https://github.com/ancker1/agentcop"}]
---
<p lang="zh-CN">Agent 配置里的字段名拼错一个字母，可以先交给静态检查器找。Emil Ancker 的 agentcop 文档说明，工具能扫描当前目录，检查 AGENTS.md、CLAUDE.md、技能文件和多种编辑器的 Agent 规则，也覆盖部分客户端的 MCP 配置，也就是声明可连接工具的设置。</p>

<p lang="en">A misspelled setting in an agent config is something a linter can catch. Emil Ancker’s agentcop docs describe a scan of the current directory that covers AGENTS.md, CLAUDE.md, skill files, and agent rules for several editors. It also checks MCP configuration, which defines tool connections, for several clients.</p>

<p lang="zh-CN">如果想知道它对自己的仓库有多大用处，可以先从仓库根目录跑普通扫描，看看报告是否指出了字段名、工具名或文件位置的问题。README 对这些问题列出了自动修正示例，也用 v0.2.0 演示了如何在 Git 提交前运行检查。本文依据文档，未运行扫描。<a href="https://github.com/ancker1/agentcop">agentcop 官方仓库</a></p>

<p lang="en">To see how it fits your repo, start with a plain scan from the repository root and look for findings about field names, tool names, or file locations. The README lists those among its automatic fixes and uses v0.2.0 in an example of running the linter before a Git commit. This write-up is based on the docs. We haven’t run the scan. <a href="https://github.com/ancker1/agentcop">Official agentcop repository</a></p>
