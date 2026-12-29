---
category: "open-source"
summaryEn: "Jericho puts the human steps blocking coding agents in a Mac menu-bar list and tries to resume the relevant session when they are done."
summaryZh: "Jericho 把阻塞编码代理的人工步骤放进 Mac 菜单栏，完成后尝试唤回对应会话。"
tags: ["coding-agents", "macos", "open-source"]
titleEn: "Jericho puts coding agents’ requests for help in the Mac menu bar"
titleZh: "编码代理需要人帮忙时，Jericho 把待办放进 Mac 菜单栏"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-30T06:00:41+08:00"
sources: [{"title": "zhamann/jericho", "url": "https://github.com/zhamann/jericho"}]
---
<p lang="zh-CN">编码代理卡在需要人工登录或修改配置的步骤时，Jericho 试图把这件事放到 Mac 菜单栏的待办清单里。项目 README 举了一个部署需要添加 Tailscale 访问规则的例子：待办可以包含要打开的页面、操作说明和需要粘贴的值。</p>

<p lang="en">When a coding agent gets stuck on a step that needs a person to sign in or change a setting, Jericho aims to put the task in a Mac menu-bar list. Its README describes a deployment that needs a Tailscale access rule: the to-do can include the page to open, the action to take and the value to paste.</p>

<p lang="zh-CN">完成后勾选待办，Jericho 会尝试重新打开 Claude Code 或 Codex 会话，或向 T3 Code 线程发消息，请代理检查结果并继续；如果无法联系代理，或 Claude Code 会话仍然打开，它会复制提示供手动粘贴。项目说明也指出，代理有时会忘记创建待办，而 Jericho 不监看屏幕，需要人手动勾选或让代理确认完成。目前项目要求 macOS 14.4 或更新版本，并使用 Xcode 27 或更新版本自行构建。以上依据<a href="https://github.com/zhamann/jericho">项目文档</a>，编辑部未运行软件。</p>

<p lang="en">After the user checks off a task, Jericho tries to reopen the Claude Code or Codex session, or message the T3 Code thread, asking the agent to verify the result and continue. If it cannot reach the agent, or the Claude Code session is still open, it copies a message for manual pasting. The README notes that agents sometimes forget to create tasks, and Jericho does not watch the screen: a task stays open until a person checks it off or an agent learns it is done. The project currently requires macOS 14.4 or later and a self-build using Xcode 27 or later. This account is based on the <a href="https://github.com/zhamann/jericho">project documentation</a>; we have not run the software.</p>
