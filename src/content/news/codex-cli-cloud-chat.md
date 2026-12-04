---
category: "coding"
summaryEn: "Codex CLI 0.174.0 adds terminal commands to start or resume a Cloud chat and remembers the environment you select for each project."
summaryZh: "Codex CLI 0.174.0 加入云端聊天的新建和续聊命令，还会按项目记住你选过的云端环境。"
tags: ["codex-cli", "cloud"]
titleEn: "Codex CLI can now start and resume Cloud chats"
titleZh: "Codex CLI 现在能在终端开启和续聊云端会话"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-04T12:00:06+08:00"
sources: [{"title": "0.174.0", "url": "https://github.com/openai/codex/releases/tag/rust-v0.174.0"}]
---
<p lang="zh-CN">OpenAI 于 12 月 4 日发布 Codex CLI 0.174.0。现在可以用 <code>codex --cloud</code> 从终端发起一条云端聊天，也可以用 <code>codex resume --cloud</code> 回到已有会话。</p>

<p lang="en">OpenAI released Codex CLI 0.174.0 on December 4. You can now start a Cloud chat from the terminal with <code>codex --cloud</code> or return to an existing one with <code>codex resume --cloud</code>.</p>

<p lang="zh-CN">如果这次新聊天要用指定的云端环境，运行 <code>codex --cloud --env &lt;ENV_ID&gt;</code>，把占位符换成环境 ID。终端会按项目记住你选过的环境，几个项目各用一套环境时，无需每次都重新指定。<a href="https://github.com/openai/codex/releases/tag/rust-v0.174.0">官方发布说明</a></p>

<p lang="en">To choose an environment for a new chat, run <code>codex --cloud --env &lt;ENV_ID&gt;</code> with your environment ID. The terminal remembers your selection per project, so projects that use different environments can each keep their own selection. <a href="https://github.com/openai/codex/releases/tag/rust-v0.174.0">Official release notes</a></p>
