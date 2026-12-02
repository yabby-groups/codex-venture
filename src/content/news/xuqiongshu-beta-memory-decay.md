---
category: "open-source"
summaryEn: "In this open-source AI companion, memories recalled together form stronger links and unused links fade. The beta stores project data locally and sends conversations to your chosen model provider."
summaryZh: "这款开源 AI 伙伴会加强经常被一起想起的记忆关联，让少用的关联逐渐减弱。Beta 版把项目数据保存在本机，聊天内容会发给你选择的模型服务商。"
tags: ["xuqiongshu", "ai-companions", "memory"]
titleEn: "How Xuqiongshu decides which memory links fade"
titleZh: "虚穹枢的 AI 伙伴会淡忘哪些记忆关联？"
type: "open-source"
version: "Local edition, Beta"
verified: "2026-12-02"
status: "current"
tested: false
project: "1a87ade27fee2c1559a001c1b3dfa1cc1880663f22e42e7bf4085b856c849a13"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-02T22:00:39+08:00"
sources: [{"title": "mooxy3/xuqiongshu", "url": "https://github.com/mooxy3/xuqiongshu"}]
---
<p lang="zh-CN">虚穹枢把每件事当作一个记忆节点。按项目 README 的描述，两件事经常被一起想起，它们之间的关联就会增强，少用的关联则会逐渐减弱。项目还设计了休眠阶段，用来整理白天形成的记忆。</p>

<p lang="en">Xuqiongshu treats each remembered event as a node. The project README describes how recalling two events together strengthens their connection, while connections that go unused gradually weaken. The companion also has a sleep phase designed to consolidate memories formed during the day.</p>

<p lang="zh-CN">这种设计让反复聊到的事有机会形成更强的联系，也让很少提起但仍然重要的事更值得拿来检验回忆效果。README 解释了关联如何变化，实际能否在需要时想起一件旧事，仍待试用验证。</p>

<p lang="en">Recurring topics can build stronger connections under this design. That makes an old, rarely mentioned detail that still matters a good test of recall. The README explains how connections change. Whether the companion brings up a particular memory when it matters remains a question for hands-on testing.</p>

<p lang="zh-CN">本机版目前处于 Beta，需要 Node.js 22.13 或更新版本。README 说项目数据保存在本机的 data/ 目录，并建议升级前备份该目录。聊天时，对话会发给你选择的模型服务商。<a href="https://github.com/mooxy3/xuqiongshu">虚穹枢项目仓库</a></p>

<p lang="en">The local edition is in beta and requires Node.js 22.13 or later. The README says it stores project data in a local data/ directory and recommends backing up that directory before upgrades. When you chat, the conversation is sent to your chosen model provider. <a href="https://github.com/mooxy3/xuqiongshu">Xuqiongshu project repository</a></p>
