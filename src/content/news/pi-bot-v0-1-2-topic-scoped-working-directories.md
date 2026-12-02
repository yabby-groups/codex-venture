---
category: "agents"
summaryEn: "In Pi Bot v0.1.2, an approved temporary working directory stays with the topic that requested it, preserving the default for later tasks."
summaryZh: "Pi Bot v0.1.2 将审批通过的临时派单目录限定在当前话题。群聊可以临时把任务派到另一个项目，后续话题照常使用默认目录。"
tags: ["pi-bot", "agent-collaboration", "working-directories"]
titleEn: "Pi Bot keeps temporary working directories within the current topic"
titleZh: "Pi Bot 群聊的临时工作目录只对当前话题生效"
editorial: {"score": 57, "tier": "standard", "audience": "core"}
published: "2026-12-02T12:00:22+08:00"
sources: [{"title": "Pi Bot v0.1.2", "url": "https://github.com/w01fb0ss/PiBot/releases/tag/v0.1.2"}]
---
<p lang="zh-CN">在 Pi Bot 群聊里临时把任务派到另一个项目目录，审批通过后，这个目录只对当前话题生效。Pi Bot 项目在 12 月 1 日发布的 <a href="https://github.com/w01fb0ss/PiBot/releases/tag/v0.1.2">v0.1.2</a> 中调整了临时派单目录的作用范围，后续话题仍可沿用原来的默认工作目录。</p>

<p lang="en">When you approve a temporary working directory for a group task in Pi Bot, it now applies only to the topic where you assigned the task. The project shipped the change in <a href="https://github.com/w01fb0ss/PiBot/releases/tag/v0.1.2">v0.1.2</a> on December 1, so later topics can still use the original default directory.</p>

<p lang="zh-CN">Pi Bot 的项目说明介绍了能运行命令和编辑文件的 Bot 群聊。比如，群聊平时在项目 A 里工作，临时让 Bot 去项目 B 改一个文件时，可以为这次派单审批项目 B 的目录。另开话题处理项目 A 的任务时，默认目录仍指向项目 A。</p>

<p lang="en">The project README describes group chats where bots can run commands and edit files. If your group usually works in project A and you need a bot to edit a file in project B, you can approve project B’s directory for that assignment. When you open a new topic for a task in project A, it can still use project A as the default.</p>
