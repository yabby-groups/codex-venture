---
category: "coding"
summaryEn: "Fake GitHub replies reuse details from bug reports to persuade developers to run a remote script. A report documents cases involving Codex and Claude Code."
summaryZh: "虚假 GitHub 回复借用故障帖中的细节，诱导开发者运行远程脚本。一篇报道记录了涉及 Codex 和 Claude Code 的案例。"
tags: ["github", "codex", "claude-code", "security"]
titleEn: "Fake GitHub fixes borrow your error message to push malware"
titleZh: "虚假 GitHub 修复借用报错信息，诱导开发者运行恶意脚本"
type: "stories"
version: "2026-12-19 report"
verified: "2026-12-20"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-20T04:03:43+08:00"
sources: [{"title": "Fake Fixes in OpenAI Codex, Claude Code GitHub Issues Push Malware", "url": "https://www.bleepingcomputer.com/news/security/fake-fixes-in-openai-codex-claude-code-github-issues-push-malware"}]
---
<p lang="zh-CN">一条 GitHub issue 回复即使准确引用了你的报错和版本号，也可能是在诱导你运行恶意脚本。<a href="https://www.bleepingcomputer.com/news/security/fake-fixes-in-openai-codex-claude-code-github-issues-push-malware">BleepingComputer 记者 Ax Sharma 报道</a>，有人针对 OpenAI Codex、Anthropic Claude Code 等项目的故障帖编写虚假修复建议，假称遇到过相同问题，再要求用户在 PowerShell 中运行一条命令。</p>

<p lang="en">A GitHub issue reply can quote your exact error and version number and still be an attempt to get you to run a malicious script. <a href="https://www.bleepingcomputer.com/news/security/fake-fixes-in-openai-codex-claude-code-github-issues-push-malware">BleepingComputer reporter Ax Sharma described</a> fake fixes tailored to bug reports in projects including OpenAI Codex and Anthropic Claude Code. The replies claimed the writer had experienced the same problem and asked users to run a PowerShell command.</p>

<p lang="zh-CN">报道援引一名不愿具名的研究者称，其发现了 45 个仓库中的 50 条恶意评论；BleepingComputer 检查了其中多个案例。报道还称，至少一名报告问题的开发者似乎运行了命令。研究者认为这些回复可能由 AI 生成，但这一点未经证实。</p>

<p lang="en">The report quotes an unnamed researcher who found 50 malicious comments across 45 repositories; BleepingComputer reviewed several examples. It also reported that at least one developer who filed a bug appeared to have run the command. The researcher suggested the replies might be AI-generated, but that remains unconfirmed.</p>

<p lang="zh-CN">排查故障时，先核对回复者是否为项目维护者，再查找项目的官方修复记录，并弄清命令会下载和执行什么。针对你的错误写出的解释，本身不能证明命令可信。</p>

<p lang="en">When troubleshooting, check whether the commenter is a project maintainer, look for an official fix, and understand what a command downloads and executes before running it. An explanation tailored to your error does not by itself establish that the command is trustworthy.</p>
