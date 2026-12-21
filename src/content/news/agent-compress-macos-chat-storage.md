---
category: "coding"
summaryEn: "A macOS project moves duplicate media out of old agent sessions and compresses their records, with limits on supported media and already-compressed Codex files."
summaryZh: "这个 macOS 项目移出旧 Agent 会话中的重复媒体并压缩记录；支持的媒体格式和已压缩的 Codex 文件都有边界。"
tags: ["macos", "coding-agents", "storage"]
titleEn: "Agent-compress tackles the disk space used by old agent chats"
titleZh: "Agent 聊天记录占满磁盘？agent-compress 处理旧会话里的重复媒体"
type: "insights"
version: "README verified 2026-12-21"
verified: "2026-12-21"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-21T16:07:17+08:00"
sources: [{"title": "Show HN: Agent-compress – open-source tool to shrink AI agent chats on macOS", "url": "https://github.com/CryogenicPlanet/agent-compress"}]
---
<p lang="zh-CN">长期让编码 Agent 查看截图和视频，旧会话可能悄悄占去不少磁盘空间。CryogenicPlanet 的 <a href="https://github.com/CryogenicPlanet/agent-compress">agent-compress</a> 面向 macOS 上的这个问题：它把重复媒体移出会话，并利用文件系统压缩旧记录，项目称处理后仍可搜索和继续会话。</p>

<p lang="en">Screenshots and videos in old coding-agent sessions can quietly consume disk space. CryogenicPlanet’s <a href="https://github.com/CryogenicPlanet/agent-compress">agent-compress</a> addresses that problem on macOS by moving duplicate media out of sessions and using filesystem compression on old records. The project says the chats remain searchable and resumable.</p>

<p lang="zh-CN">README 列出的单机结果中，闲置至少一周的 Codex 记录从 7.7 GB 降到 0.8 GB，Claude Code 记录从 6.4 GB 降到 2.0 GB；这不是其他机器的节省保证。工具只移出 PNG、JPEG、MP4 和 MP3，跳过 Codex 已压缩的 <code>.jsonl.zst</code> 记录。以上依据项目资料，编辑部未运行测试。</p>

<p lang="en">In the README’s single-machine example, Codex records idle for at least a week fell from 7.7 GB to 0.8 GB, and Claude Code records from 6.4 GB to 2.0 GB. Those figures do not guarantee savings elsewhere. The tool moves only PNG, JPEG, MP4 and MP3 media, and skips Codex records already compressed as <code>.jsonl.zst</code>. This account is based on project documentation; we did not run the tool.</p>
