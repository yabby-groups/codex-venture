---
category: "open-source"
summaryEn: "Syntopica/agents proposes a shared home for rules and skills across three coding assistants, with source-build requirements and macOS-only CI coverage."
summaryZh: "syntopica/agents 提议在一处维护三个编码助手的规则和 skills；使用前需考虑源码构建要求与仅覆盖 macOS 的 CI。"
tags: ["coding-agents", "claude-code", "codex", "cursor"]
titleEn: "One place for coding-agent rules, with macOS-only CI coverage"
titleZh: "把编码助手的规则放在一处维护，但 CI 目前只覆盖 macOS"
type: "insights"
version: "README，2026-12-28 核实"
verified: "2026-12-28"
status: "current"
tested: false
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-28T16:00:10+08:00"
sources: [{"title": "syntopica/agents", "url": "https://github.com/syntopica/agents"}]
---
<p lang="zh-CN">同一条 shell 脚本规则，在一个编码助手里扩展到 <code>.bash</code> 文件，另一个助手的副本却仍只覆盖 <code>.sh</code>：<a href="https://github.com/syntopica/agents">syntopica/agents</a> 用这个例子说明多份规则容易逐渐不一致。项目 README 提出的方向是为 Claude Code、Codex 和 Cursor 在一处维护规则与 skills。</p>

<p lang="en">A shell-script rule gets updated to cover <code>.bash</code> files in one coding assistant, while a copy in another still covers only <code>.sh</code>. <a href="https://github.com/syntopica/agents">Syntopica/agents</a> uses that example to explain how duplicated instructions can drift. Its README proposes maintaining rules and skills in one place for Claude Code, Codex, and Cursor.</p>

<p lang="zh-CN">尝试前需要留意平台边界：项目须从源码构建，Node.js 要求至少为 22.13，钩子使用 Bash 和 Python 3。README 称其持续集成只在 macOS 上构建和测试，Linux 与 Windows 没有 CI 覆盖；这并不等于它们必然无法使用。本文依据项目文档，本站未运行该工具。</p>

<p lang="en">There are platform boundaries to consider before trying it. The toolkit must be built from source, requires Node.js 22.13 or newer, and uses Bash and Python 3 for its hooks. The README says CI builds and tests run on macOS only, with no CI coverage for Linux or Windows; that does not by itself mean those platforms cannot work. This account is based on the project documentation; we did not run the tool.</p>
