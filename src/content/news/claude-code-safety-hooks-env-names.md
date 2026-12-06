---
category: "agents"
summaryEn: "A configuration check can start with a request for names and set status. Playground Giants documents two hooks that check for recognized secret exposures during tool use and prompt submission."
summaryZh: "核对配置时，先把请求限定在变量名和设置状态。Playground Giants 的两个 hook 分别在调用工具前和提交提示词时检查可识别的凭据泄露路径。"
tags: ["claude-code", "hooks", "secrets"]
titleEn: "Ask Claude Code to report only environment variable names and whether they’re set"
titleZh: "让 Claude Code 只报告环境变量名和是否已设置"
type: "insights"
version: "Claude Code hooks, Python 3.9+"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-06T08:04:32+08:00"
sources: [{"title": "Show HN: Claude Code hooks that stop agents from reading secret values", "url": "https://github.com/alittlenerdy/claude-code-safety-hooks"}]
---
<p lang="zh-CN">排查配置时，可以这样问 Claude Code：「核对项目所需的环境变量，只报告变量名和是否已设置。」按 Playground Giants 的开源项目 claude-code-safety-hooks 的 README，PreToolUse hook 会在调用工具前加一道检查，拦截它识别出的、可能把敏感值带入会话记录的命令或文件读取，并提示改用只查看变量名的方式。<a href="https://github.com/alittlenerdy/claude-code-safety-hooks">项目 README</a></p>

<p lang="en">When troubleshooting configuration, try asking Claude Code to check the project’s required environment variables and report only their names and whether they’re set. The README for Playground Giants’ open-source claude-code-safety-hooks project describes a second check before tool use. Its PreToolUse hook blocks commands or file reads it recognizes as likely to expose secret values in the transcript and suggests a names-only alternative. <a href="https://github.com/alittlenerdy/claude-code-safety-hooks">Project README</a></p>

<p lang="zh-CN">从编辑器里选中一行配置再发给 Agent 时，检查发生在提示词提交环节。README 说，UserPromptSubmit hook 会拦截含有它能识别的凭据的提示词。项目要求 Python 3.9 或更新版本。本文依据 README，编辑部未测试两个 hook 的实际拦截范围。</p>

<p lang="en">If you select a line of configuration in your editor and send it to the agent, the check happens when you submit the prompt. The README says the UserPromptSubmit hook blocks prompts containing credentials it recognizes. The project requires Python 3.9 or later. We reviewed the README without testing what either hook catches.</p>
