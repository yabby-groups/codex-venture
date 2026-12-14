---
category: "coding"
summaryEn: "Taset Neo’s early beta proposes a local, searchable record of foreground window text for people and coding agents."
summaryZh: "Taset Neo 早期测试版尝试在本机记录前台窗口文字，让用户和编码 Agent 日后检索；使用前需要考虑是否愿意保留这些工作内容。"
tags: ["coding-agents", "macos", "local-data"]
titleEn: "Taset Neo lets coding agents search a record of foreground window text"
titleZh: "Taset Neo 让编码 Agent 检索前台窗口的文字记录"
type: "insights"
version: "early beta; macOS 26 on Apple silicon"
verified: "2026-12-14"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-14T16:07:20+08:00"
sources: [{"title": "Show HN: Taset Neo – your coding agents know what you did yesterday", "url": "https://github.com/taset-neo/taset"}]
---
<p lang="zh-CN">想让编码 Agent 找回昨天在其他应用里看到的文字，Taset Neo 提供了一种思路：记录前台窗口中的文字，再让用户和 Claude Code、Codex 等 Agent 搜索。项目 README 称，记录保存在本机，不保留截图或视频，也无需账户。</p>

<p lang="en">Taset Neo offers a way for a coding agent to find text you saw in another app yesterday: it records words in the foreground window so that you and agents such as Claude Code and Codex can search them later. Its README says the record stays on the computer, retains no screenshots or video, and requires no account.</p>

<p lang="zh-CN">这也意味着工具需要读取工作时前台窗口里的文字，是否适合取决于你愿不愿意在本机保留这些内容。<a href="https://github.com/taset-neo/taset">项目文档</a>将其标为早期测试版，主要面向 Apple Silicon 和 macOS 26；Windows 预览版的测试较少。以上是对项目资料的介绍，我们没有运行或验证其记录和隐私行为。</p>

<p lang="en">That design requires reading text in the window you are using, so the choice depends on whether you want a local record of that material. The <a href="https://github.com/taset-neo/taset">project documentation</a> describes an early beta focused on Apple silicon and macOS 26; its Windows preview has received less testing. This is a description of the documentation, not a test of the recording or privacy behavior.</p>
