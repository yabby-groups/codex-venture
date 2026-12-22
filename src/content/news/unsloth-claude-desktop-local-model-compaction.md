---
category: "open-source"
summaryEn: "Unsloth’s beta adds a Claude Desktop connection for loaded local models and controls for when long chats are compacted."
summaryZh: "Unsloth 的测试版新增 Claude Desktop 本地模型连接入口，并允许用户调整长对话的自动压缩阈值。"
tags: ["unsloth", "claude-desktop", "local-models", "context-management"]
titleEn: "Connect Claude Desktop to a local model with Unsloth"
titleZh: "用 Unsloth 将 Claude Desktop 接到本地模型"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-22T12:00:11+08:00"
sources: [{"title": "Compaction Improvements", "url": "https://github.com/unslothai/unsloth/releases/tag/v0.1.940-beta"}]
---
<p lang="zh-CN">Unsloth v0.1.940-beta 为已加载的本地模型提供了 Claude Desktop 连接入口：在 Unsloth 中打开 Settings &gt; Agents &gt; Claude Desktop，选择 Connect。发布说明称，该功能支持 macOS、Windows 和 Linux；也可以运行 <code>unsloth start claude --app</code> 发起连接。</p>

<p lang="en">Unsloth v0.1.940-beta adds a way to connect Claude Desktop to a loaded local model. In Unsloth, open Settings &gt; Agents &gt; Claude Desktop and select Connect. The release notes say the connection works on macOS, Windows and Linux; alternatively, run <code>unsloth start claude --app</code>.</p>

<p lang="zh-CN">长对话也多了一个可调设置：上下文计量器中的 Auto-compact at 可为当前聊天或该模型的后续聊天设置自动压缩阈值，旁边还有剩余 token 数和手动 Compact 按钮。压缩用于在上下文空间接近耗尽时整理对话；项目方称，GGUF 聊天现在能在思考、工具调用或长回复填满上下文窗口后继续，压缩也会保留用户的纠正、模型计划和最新的简短工具结果。这些恢复效果来自发布说明，尚未经过本站实测。</p>

<p lang="en">For long conversations, the context meter now has an Auto-compact at setting that can apply to the current chat or future chats using the model, alongside a remaining-token count and a manual Compact button. Compaction reorganizes conversation context as available space runs low. According to the project, GGUF chats can now continue when thinking, a tool call or a long reply fills the context window, and compaction retains user corrections, the model’s plan and recent short tool results. These recovery claims come from the release notes and have not been independently tested by Codex Venture.</p>
