---
category: "coding"
summaryEn: "Gym uses coding-agent histories to suggest topics for hands-on labs, with model-generated estimates that need interpretation."
summaryZh: "gym 从编码代理会话中寻找值得补课的主题，生成亲手完成的小练习；时间和占比则需要结合模型判断的局限来看。"
tags: ["coding-agents", "learning", "gym"]
titleEn: "Gym turns coding-agent sessions into hands-on practice"
titleZh: "让编码代理的会话记录变成亲手练习"
type: "insights"
version: "README as verified 2026-12-23"
verified: "2026-12-23"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-23T16:09:11+08:00"
sources: [{"title": "Gym: A TUI that turns your AI coding sessions into foundational training labs", "url": "https://github.com/medunes/gym"}]
---
<p lang="zh-CN">让编码代理完成陌生任务后，gym 提供了一个补课思路：读取已有会话，找出代理替你做过的工作，再由你挑选主题，生成一份需要亲手完成、不能借助 AI 的 GYM.md 小练习。</p>

<p lang="en">After a coding agent handles an unfamiliar task, gym offers a way to revisit the work: it reads existing sessions, identifies work the agent did for you, and lets you choose a topic for a GYM.md lab to complete by hand, without AI.</p>

<p lang="zh-CN">项目 <a href="https://github.com/medunes/gym">README</a> 称，gym 可读取磁盘上的 Claude Code、Codex CLI 和 opencode 会话，也支持 Claude 应用导出的聊天记录；分析使用你选择的代理，并包含会话压缩前的历史。它给出的主题、时间和占比依赖模型对会话的判断，因此适合用来寻找练习线索，而不是精确计时。项目还建议用 gym doctor 将会话数量与你自己的记录对照：Codex 和 opencode 的读取行为依据测试样本实现。以上是文档介绍，尚未经过本站运行验证。</p>

<p lang="en">According to the project <a href="https://github.com/medunes/gym">README</a>, gym reads Claude Code, Codex CLI and opencode sessions from disk, as well as chats exported from the Claude app. It uses an agent of your choice for analysis and includes history from before session compaction. Its topics, time estimates and shares depend on a model’s interpretation, so they are useful prompts for practice rather than precise measurements. The project recommends comparing session counts from gym doctor with your own records: its Codex and opencode readers are based on test fixtures. This account is based on documentation; we have not run the project.</p>
