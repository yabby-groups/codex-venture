---
category: "coding"
summaryEn: "Execlock proposes locking down coding-agent execution entry points for review, with an important distinction between restoring a changed file and blocking a write."
summaryZh: "execlock 尝试把编码助手的自动执行入口纳入锁文件和审查，同时提醒读者区分事后恢复与事前阻止。"
tags: ["coding-agents", "security", "configuration"]
titleEn: "A lockfile for the configuration coding agents run"
titleZh: "给编码助手的自动执行配置加一把锁"
type: "insights"
version: "README accessed 2026-12-14"
verified: "2026-12-14"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-14T20:03:30+08:00"
sources: [{"title": "Show HN: Execlock – a lockfile for the files AI coding agents run automatically", "url": "https://github.com/gkganesh12/execlock"}]
---
<p lang="zh-CN">共享仓库里，一处看似普通的配置改动可能改变编码助手自动运行的内容。execlock 作者 gkganesh12 在项目 README 中介绍了一种检查方式：扫描 hooks、MCP 服务器、插件等入口，将其固定在 <code>agent.lock</code> 中，并在这些内容变化时让 CI 检查失败。项目还声称能标记疑似载荷的命令，供维护者审查。</p>

<p lang="en">In a shared repository, an ordinary-looking configuration change can alter what a coding assistant runs automatically. In the project README, execlock author gkganesh12 describes a way to check those entry points: scan hooks, MCP servers, plugins and other configuration, pin them in <code>agent.lock</code>, and fail a CI check when they change. The project also says it can flag commands that resemble payloads for review.</p>

<p lang="zh-CN">README 列出的支持对象包括 Claude Code、Codex、Cursor 和 VS Code 等。一个关键取舍是恢复时机：<code>watch</code> 在文件写入后才恢复，期间若载荷已经运行，恢复无法撤销执行；项目建议需要在写入前阻止改动时使用 <code>protect</code>。这是一篇基于项目文档的介绍，编辑部未运行该工具；具体覆盖范围和使用方式应以<a href="https://github.com/gkganesh12/execlock">官方项目文档</a>为准。</p>

<p lang="en">The README lists support for tools including Claude Code, Codex, Cursor and VS Code. Timing is an important tradeoff: <code>watch</code> restores a file after it has been written, so restoration cannot undo a payload that ran in the intervening window. The project recommends <code>protect</code> when writes need to be blocked beforehand. This account is based on the project documentation; we have not run the tool. Consult the <a href="https://github.com/gkganesh12/execlock">official project documentation</a> for its precise coverage and use.</p>
