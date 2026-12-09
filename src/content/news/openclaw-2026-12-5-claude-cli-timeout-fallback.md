---
category: "agents"
summaryEn: "OpenClaw skips model fallback when Claude CLI times out after starting a tool. If you retry by hand, check what the first attempt may already have changed."
summaryZh: "Claude CLI 启动工具后超时，OpenClaw 会跳过模型回退。手动补跑前，先确认第一次执行已经改动了什么。"
tags: ["openclaw", "claude-cli", "automation"]
titleEn: "OpenClaw skips model fallback when Claude CLI times out after starting a tool"
titleZh: "Claude CLI 启动工具后超时，OpenClaw 跳过模型回退"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-09T16:00:40+08:00"
sources: [{"title": "openclaw 2026.12.5", "url": "https://github.com/openclaw/openclaw/releases/tag/v2026.12.5"}]
---
<p lang="zh-CN">如果 Claude CLI 在已经启动工具后超时，OpenClaw 2026.12.5 会跳过这次模型回退，避免备用模型把命令再跑一遍。这项改动随 12 月 8 日发布的版本上线。发布说明感谢 @stealthybear、@LiuwqGit 和 @obviyus 的贡献。</p>

<p lang="en">When a Claude CLI turn times out after starting a tool, OpenClaw 2026.12.5 skips model fallback so the backup model won’t run the command a second time. The change shipped on December 8. The release notes credit @stealthybear, @LiuwqGit, and @obviyus.</p>

<p lang="zh-CN">超时时，工具可能已经写入文件，也可能只做完了一部分。手动补跑前，先检查文件变更，或到接收操作的外部系统里看一眼，再决定还需要执行哪些步骤。</p>

<p lang="en">By the time a turn times out, the tool may have written a file or completed only part of the operation. Before retrying manually, check what changed on disk or in the external system the tool acted on, then decide which steps still need to run.</p>
