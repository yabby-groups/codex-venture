---
category: "open-source"
summaryEn: "XDG saves source fingerprints alongside reports and command logs so the next coding session can tell which source state a check covered."
summaryZh: "XDG 把源码指纹和报告、命令日志一起保存，让下一轮编码会话知道检查结果对应哪份源码。"
tags: ["xdg", "coding-agents", "verification"]
titleEn: "XDG records which source state your checks ran against"
titleZh: "Agent 说测试通过了，XDG 记录它测的是哪份源码"
type: "open-source"
version: "README check reporting reviewed 2026-12-10 UTC"
verified: "2026-12-11"
status: "current"
tested: false
project: "edf5340824bcefe4ae9e104ee6bcd8d7ed828025e98edf820df639cfda23803b"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-11T08:00:10+08:00"
sources: [{"title": "Xpotato1024/xpotato-dev-governance", "url": "https://github.com/Xpotato1024/xpotato-dev-governance"}]
---
<p lang="zh-CN">接手另一段 AI 编码会话时，一句「测试通过」可能对应的是之后又改过的代码。Xpotato Development Governance（XDG）的 README 描述了一种交接方式。工具按项目声明的计划运行检查，同时保存 JSON 报告、命令日志和源码指纹。指纹用来标识检查时对应的源码状态。</p>

<p lang="en">When you pick up work from another AI coding session, “tests passed” may refer to code that has since changed. The Xpotato Development Governance (XDG) README describes a way to record that handoff. XDG runs the project’s declared checks and saves JSON reports, command logs, and a source fingerprint. The fingerprint identifies the source state the checks ran against.</p>

<p lang="zh-CN">例如，上一轮跑完检查后又改了一处代码，接手的人可以用源码指纹判断手上的报告是否对应当前状态，再查命令日志确定要重跑的检查。XDG 采用 Apache 2.0 许可证。README 列出的环境是 Linux 或 Windows 上的 WSL，需要 Bash、Git 和 uv。本文依据项目文档，未运行验证。<a href="https://github.com/Xpotato1024/xpotato-dev-governance">XDG 项目仓库</a></p>

<p lang="en">If the previous session made one more edit after running the checks, the next developer can use the fingerprint to see whether the report matches the current source, then consult the command log to find which check to rerun. XDG uses the Apache 2.0 license. Its README lists Linux or WSL on Windows with Bash, Git, and uv. This write-up is based on the documentation. We did not run XDG. <a href="https://github.com/Xpotato1024/xpotato-dev-governance">XDG repository</a></p>
