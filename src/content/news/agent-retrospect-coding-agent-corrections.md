---
category: "open-source"
summaryEn: "This local Go tool proposes turning repeated coding-agent corrections into developer-approved experiments, without requiring a model for its default workflow."
summaryZh: "这个本地 Go 工具尝试把反复纠正编码助手的记录变成由开发者批准的改进实验，默认流程不需要模型。"
tags: ["coding-agents", "go"]
titleEn: "AgentRetrospect looks for the corrections you keep making to coding agents"
titleZh: "反复纠正编码助手？AgentRetrospect 帮你回看这些记录"
type: "insights"
version: "README，2026-12-28 核实"
verified: "2026-12-28"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-28T16:00:10+08:00"
sources: [{"title": "gosuda/AgentRetrospect", "url": "https://github.com/gosuda/AgentRetrospect"}]
---
<p lang="zh-CN">反复纠正编码助手时，<a href="https://github.com/gosuda/AgentRetrospect">AgentRetrospect</a> 提议先回看对话，找出重复出现的纠正和重试，再由开发者决定下一次尝试什么。项目 README 将它描述为本地 Go 命令行工具：默认流程不需要 API 密钥、模型、服务器或 agent 插件，也不会修改项目指令。</p>

<p lang="en">When you keep correcting a coding assistant, <a href="https://github.com/gosuda/AgentRetrospect">AgentRetrospect</a> proposes reviewing visible conversations for recurring corrections and retries, then letting the developer decide what to try next. Its README describes a local Go command-line tool whose default workflow needs no API key, model, server, or agent plugin and does not change project instructions.</p>

<p lang="zh-CN">项目称它可以读取 Claude Code、Cursor、Antigravity CLI、Oh My Pi、Codex 和 OpenCode 的对话，其他 agent 可通过 v1 JSONL 事件协议提供数据。仓库附有样例，使用 Go 1.25 或更新版本即可从源码安装并生成示例报告。开发者可以批准一项改进实验，交给另一个 agent 实施，再在新工作后复盘；文档没有证明这种方法一定能改善结果。本文依据项目文档，本站未运行该工具。</p>

<p lang="en">The project says it can read conversations from Claude Code, Cursor, Antigravity CLI, Oh My Pi, Codex, and OpenCode; other agents can provide data through its v1 JSONL event protocol. The repository includes a sample that can be used to build the tool from source and generate a report with Go 1.25 or newer. A developer can approve an experiment, bring it to another agent, and revisit it after further work, though the documentation does not establish that the method improves outcomes. This account is based on the project documentation; we did not run the tool.</p>
