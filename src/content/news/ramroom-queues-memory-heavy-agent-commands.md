---
category: "open-source"
summaryEn: "ramroom queues memory-heavy commands and uses observed peaks to inform later scheduling. Its default shutdown policy can also affect automated browsers and idle Claude Code sessions."
summaryZh: "ramroom 给吃内存的命令排队，并用运行峰值改进后续调度。内存告急时，默认清退范围还包括自动化浏览器和空闲的 Claude Code 会话。"
tags: ["ramroom", "claude-code", "codex", "memory"]
titleEn: "ramroom queues heavy builds and tests when coding agents share a laptop"
titleZh: "多路编程 Agent 共用一台电脑时，ramroom 给构建和测试排队"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-30T12:16:10+08:00"
sources: [{"title": "mcpware/ramroom", "url": "https://github.com/mcpware/ramroom"}]
---
<p lang="zh-CN">同一台笔记本上开着几路 Claude Code 和 Codex 时，ramroom 可以让吃内存的构建和测试命令等到可用内存足够再启动。项目 README 说明，<code>--mem</code> 设定的是启动门槛。命令运行后仍可能用掉更多内存，ramroom 会记录新的峰值，供下次调度参考。</p>

<p lang="en">When several Claude Code and Codex sessions share a laptop, ramroom can hold memory-heavy builds and tests until enough RAM is available. The project README describes <code>--mem</code> as a threshold for starting a command. The command can still use more memory once it runs, and ramroom records the higher peak for future scheduling.</p>

<p lang="zh-CN">内存告急时，默认清退范围还包括被识别为自动化驱动的浏览器和空闲的 Claude Code 会话，即使这些进程并非由 ramroom 启动。如果测试依赖一个持续打开的自动化浏览器，这项默认行为值得先确认。本文依据项目文档，未运行验证。<a href="https://github.com/mcpware/ramroom">项目仓库</a></p>

<p lang="en">When memory runs low, ramroom’s default shutdown policy can also close browsers it identifies as automation-controlled and idle Claude Code sessions, even if it did not launch them. That default matters if your tests depend on an automated browser staying open. This coverage is based on the project documentation without hands-on testing. <a href="https://github.com/mcpware/ramroom">Project repository</a></p>
