---
category: "coding"
summaryEn: "The local-ai-toolkit README describes using a coding agent to configure llama.cpp-backed terminal tools, including command generation with a choice to edit or explain before running."
summaryZh: "local-ai-toolkit 的 README 描述了如何借助编程 Agent 配置本地终端工具，并在运行生成的命令前选择编辑或解释。"
tags: ["local-ai-toolkit", "llama-cpp", "terminal", "local-models"]
titleEn: "A local terminal toolkit that asks before running generated commands"
titleZh: "让本地终端助手生成命令，运行前自己选择"
type: "insights"
version: "README，核实于 2026-12-19"
verified: "2026-12-20"
status: "current"
tested: false
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-20T00:04:28+08:00"
sources: [{"title": "Show HN: Local AI terminal tools over llama.cpp and Markdown knowledge", "url": "https://github.com/Dmytroportianka/local-ai-toolkit"}]
---
<p lang="zh-CN">想在没有 Wi-Fi 的路上问终端问题，local-ai-toolkit 提供了一个值得查看的思路：让已有的编程 Agent 根据机器、操作系统和 shell，交互式配置一套由本地 llama.cpp 模型驱动的工具。项目 README 将 Codex、Claude Code、Antigravity 和 OpenCode 列为可用的编程 Agent。</p>

<p lang="en">For terminal questions when Wi-Fi is unavailable, local-ai-toolkit offers an approach worth exploring: use an existing coding agent to interactively configure tools backed by local llama.cpp models for your hardware, operating system, and shell. The project README lists Codex, Claude Code, Antigravity, and OpenCode as coding agents that can help with setup.</p>

<p lang="zh-CN">按 README 的说明，<code>ai</code> 用于终端问答，也可以接收管道传入的差异或日志；<code>aicmd</code> 则将自然语言转成 shell 命令，并让使用者选择运行、复制、编辑、解释或继续调整。项目称推理默认只接受本机回环地址，显式设置 <code>LOCAL_AI_ALLOW_REMOTE=1</code> 才允许非本机地址。项目入口是 <a href="https://github.com/Dmytroportianka/local-ai-toolkit">GitHub 仓库</a>；以上为文档介绍，本文没有运行或评估模型效果。</p>

<p lang="en">According to the README, <code>ai</code> handles terminal questions and can take piped diffs or logs. <code>aicmd</code> turns natural language into a shell command, then lets the user run, copy, edit, explain, or refine it. The project says inference accepts only loopback addresses by default; non-local addresses require explicitly setting <code>LOCAL_AI_ALLOW_REMOTE=1</code>. The project is available in its <a href="https://github.com/Dmytroportianka/local-ai-toolkit">GitHub repository</a>. This account is based on the documentation; the tools and model quality were not tested for this article.</p>
