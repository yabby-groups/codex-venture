---
category: "open-source"
summaryEn: "A Claude Code plugin brings notes from earlier sessions back into view, with one consequential limit: it cannot stop a command."
summaryZh: "这个 Claude Code 插件会在后续会话中提供过去的笔记，但它无法阻止命令执行。"
tags: ["claude-code", "memory", "agents"]
titleEn: "Claude Code memory can recall a mistake after the command runs"
titleZh: "Claude Code 记住了错误，提醒却可能在命令执行后才出现"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2027-01-01T20:00:16+08:00"
sources: [{"title": "hyunjae-labs/oh-my-mem", "url": "https://github.com/hyunjae-labs/oh-my-mem"}]
---
<p lang="zh-CN">Claude Code 的跨会话记忆可以提醒它以前犯过的错，但提醒未必赶在下一次命令之前。<a href="https://github.com/hyunjae-labs/oh-my-mem">oh-my-mem</a> 的作者在 README 中展示了一个部署示例：首次部署失败后记录需要先同步，下次会话再把这条笔记交给 Claude。</p>

<p lang="en">Cross-session memory can remind Claude Code of an earlier mistake, but the reminder may arrive after the next command. The author of <a href="https://github.com/hyunjae-labs/oh-my-mem">oh-my-mem</a> shows a deployment example in the README: after a failed deployment, the plugin records that a sync is needed and supplies the note in a later session.</p>

<p lang="zh-CN">作者说明，插件不能阻止命令；如果用户消息或此前步骤都没有触发相关笔记，提醒可能要等命令执行一次后才出现。项目提供 Claude Code 插件安装方式，并称已在 macOS 和 Linux 上测试；Windows 路径尚未经过测试。需要在执行前强制生效的规则，仍需依靠实际的权限或执行限制。</p>

<p lang="en">The author says the plugin cannot block commands: if neither the user's message nor an earlier step brings up a relevant note, the reminder may come only after the command has run once. The project provides a Claude Code plugin installation method and reports testing on macOS and Linux; its Windows path has not been tested. Rules that must take effect before execution still need actual permission or execution controls.</p>
