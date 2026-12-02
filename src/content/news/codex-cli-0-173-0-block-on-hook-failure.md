---
category: "coding"
summaryEn: "Codex CLI 0.173.0 lets supported synchronous hooks stop a command or MCP tool call when a required pre-run check fails."
summaryZh: "Codex CLI 0.173.0 为受支持的同步钩子增加了阻断选项。前置检查失败时，命令或 MCP 工具调用可以就此停下。"
tags: ["codex-cli", "hooks", "mcp"]
titleEn: "Codex CLI can now block a tool call when its pre-run check fails"
titleZh: "Codex CLI 的前置检查失败时，现在可以拦下工具调用"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-02T12:00:22+08:00"
sources: [{"title": "0.173.0", "url": "https://github.com/openai/codex/releases/tag/rust-v0.173.0"}]
---
<p lang="zh-CN">如果一个命令必须先通过校验才能执行，Codex CLI 现在可以在检查失败时拦下这次调用。OpenAI 于 12 月 2 日发布的 <a href="https://github.com/openai/codex/releases/tag/rust-v0.173.0">0.173.0</a> 为受支持的同步命令和 MCP 工具钩子增加了 <code>onFailure: block</code> 选项。启用后，工具运行前触发的 <code>PreToolUse</code> 检查一旦失败，这次工具调用就不会执行。</p>

<p lang="en">If a command requires a successful validation check before it runs, Codex CLI can now stop the call when that check fails. In <a href="https://github.com/openai/codex/releases/tag/rust-v0.173.0">0.173.0</a>, released December 2, OpenAI added an <code>onFailure: block</code> option for supported synchronous command and MCP tool hooks. With the option enabled, a failed <code>PreToolUse</code> check prevents that tool call from running.</p>

<p lang="zh-CN">这项设置适合必须拿到校验结果的操作。例如，团队要求先校验目标路径才能运行某条命令，就可以让校验程序出错时也停住这次调用。</p>

<p lang="en">This is useful when an operation depends on a validation result. If your team requires a destination path check before a command runs, for example, an error in the checker itself can now stop that call.</p>
