---
category: "coding"
summaryEn: "Codex 0.178.0 adds a way to start a goal, toggle Persistent mode and steer a running turn in supported chats."
summaryZh: "Codex 0.178.0 在支持的聊天中加入目标启动、持续模式切换和运行中引导控制。"
tags: ["codex", "coding-agents"]
titleEn: "Codex adds goal and mid-task steering controls"
titleZh: "Codex 加入目标启动与任务中途引导控制"
editorial: {"score": 66, "tier": "standard", "audience": "core"}
published: "2026-12-16T10:01:02+08:00"
sources: [{"title": "0.178.0", "url": "https://github.com/openai/codex/releases/tag/rust-v0.178.0"}]
---
<p lang="zh-CN">Codex 0.178.0 为支持的聊天加入了控制长任务的方式：先单独运行 <code>/goal</code>，再发送任务；运行期间可按 <code>Tab</code> 补充方向，即使当前轮次正在休眠也可以引导。</p>

<p lang="en">Codex 0.178.0 adds controls for longer tasks in supported chats. Run <code>/goal</code> on its own, then send the task. While the turn is running, press <code>Tab</code> to steer it, including when it is sleeping.</p>

<p lang="zh-CN">同一版本还可用 <code>/persistent</code> 切换持续模式。发布说明没有解释该模式的具体运行机制或支持哪些聊天，因此使用前仍需在自己的聊天环境中确认这些控制项是否可用。</p>

<p lang="en">The same release adds <code>/persistent</code> to toggle Persistent mode. The release notes do not explain the mode’s operation or identify every supported chat, so availability needs to be checked in the chat where you intend to use it.</p>
