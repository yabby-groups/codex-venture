---
category: "open-source"
summaryEn: "A Windows-oriented project splits long coding goals into fresh-context tasks and commits after tests pass, with milestone check-ins and a short list of supported workers."
summaryZh: "这个面向 Windows 的项目把长编码目标拆成独立上下文任务，测试通过后提交，并在里程碑等待用户确认。"
tags: ["coding-agents", "windows", "automation"]
titleEn: "Orchestrator gives each coding task a fresh context before testing and committing"
titleZh: "让编程代理跑长任务：每项任务换新上下文，通过测试再提交"
type: "open-source"
version: "README snapshot verified 2026-12-23"
verified: "2026-12-24"
status: "current"
tested: false
project: "30e31ecb87f51d828b85166141df7a7f00a84b8286d7e8378e42481c069ae4d1"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-24T02:00:04+08:00"
sources: [{"title": "kackbeam/orchestrator", "url": "https://github.com/kackbeam/orchestrator"}]
---
<p lang="zh-CN">想让编程代理处理一项长任务，<a href="https://github.com/kackbeam/orchestrator">Orchestrator</a> 的做法是先把目标拆成里程碑和小任务：每个任务都交给一个从空白上下文开始的代理，工具自行运行测试，通过后才提交到 Git，并在每个里程碑询问用户。</p>

<p lang="en"><a href="https://github.com/kackbeam/orchestrator">Orchestrator</a> breaks a coding goal into milestones and small tasks, giving each task to an agent with a fresh context. According to its README, the tool runs the task’s test itself, commits to Git when the test passes, and asks the user at each milestone.</p>

<p lang="zh-CN">这个项目面向长时间运行，可使用本地 Ollama、云端 DeepSeek 或两者混合，并提供手机查看进度的入口。但它是在 Windows 上开发和测试的，需要 Python 3.12 以上；界面和完整手册为丹麦语。README 列出的 worker 仅包括 DeepSeek Harness、Hermes Agent 和 Claude Code，接入其他代理需要修改代码。这些是项目文档描述的设计，并非运行效果验证。</p>

<p lang="en">The project is designed for long runs with local Ollama, cloud DeepSeek, or a mix, and offers a way to follow progress on a phone. It was developed and tested on Windows and requires Python 3.12 or later; its interface and full manual are in Danish. The README lists DeepSeek Harness, Hermes Agent, and Claude Code as workers, with code changes needed for other agents. These are documented design claims, not a verification of how well an unattended run performs.</p>
