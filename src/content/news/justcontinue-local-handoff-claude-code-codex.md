---
category: "open-source"
summaryEn: "Justcontinue saves local handoff notes for switching between Claude Code and Codex, with a 24-hour automatic loading window and a limited manual testing scope."
summaryZh: "Justcontinue 用本地笔记在 Claude Code 和 Codex 之间交接工作：自动载入窗口为 24 小时，手动测试范围目前仅覆盖 macOS 命令行。"
tags: ["claude-code", "codex", "mcp", "developer-tools"]
titleEn: "Justcontinue carries work notes between Claude Code and Codex"
titleZh: "Claude Code 用量耗尽后，Justcontinue 把工作笔记交给 Codex"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-31T22:00:18+08:00"
sources: [{"title": "sri-teja/justcontinue", "url": "https://github.com/sri-teja/justcontinue"}]
---
<p lang="zh-CN">Claude Code 用量耗尽时，<a href="https://github.com/sri-teja/justcontinue">Justcontinue</a> 的目标是让开发者打开 Codex、输入“continue”，从本地笔记接着处理未完成的工作；反过来从 Codex 切换到 Claude Code 也适用。项目 README 称，这些笔记涵盖原始请求、完成情况、失败记录和改动过的文件。</p>

<p lang="en">When Claude Code reaches its usage limit, <a href="https://github.com/sri-teja/justcontinue">Justcontinue</a> aims to let a developer open Codex, type “continue,” and pick up unfinished work from local notes. It also supports switching from Codex to Claude Code. According to the project README, the notes cover the original request, completed work, failures and changed files.</p>

<p lang="zh-CN">README 介绍，初始化会为两个命令行工具添加钩子和一个小型本地 MCP 服务器。设置前会展示改动并备份钩子配置。每轮结束后保存简短笔记；如果用量限制、崩溃或按下 Esc 截断了一轮，下次打开客户端时会从会话文件更新笔记。</p>

<p lang="en">The README says setup adds hooks and a small local MCP server to both command-line tools. It shows the changes first and backs up hook settings. A short note is saved after each turn; if a usage limit, crash or Esc interrupts a turn, the note is updated from the session file when the next client opens.</p>

<p lang="zh-CN">笔记在 24 小时内自动载入，之后最多可在 14 天内按工作名称请求。项目作者称，目前只在 macOS 上手动测试过两个命令行工具；桌面应用、Linux 和 Windows 尚未手动测试。笔记由规则选取内容，可能遗漏细节，因此接手的客户端仍需核对实际文件。这是基于项目文档的介绍，尚无本刊运行结果。</p>

<p lang="en">Notes load automatically for 24 hours; after that, users can request the work by name for up to 14 days. The project author says manual testing has so far covered the two command-line tools on macOS, but not desktop apps, Linux or Windows. The notes are selected by rules and can miss details, so the receiving client still needs to check the actual files. This account is based on project documentation; we have not run the tool.</p>
