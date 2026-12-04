---
category: "agents"
summaryEn: "Pi Bot v0.1.3 can approve repeated commands of the same kind for one round. The task-wide auto-approval checkbox is selected by default, and paired Android phones can handle remote approvals."
summaryZh: "Pi Bot v0.1.3 可以一次放行本轮同类操作。派活卡片则默认勾选整项任务自动批准，配对后的 Android 手机可以远程处理审批。"
tags: ["pi-bot", "agent", "android"]
titleEn: "Pi Bot adds per-round agent approvals, with task-wide auto-approval checked by default"
titleZh: "Pi Bot 新增按轮放行，派活时仍需留意默认勾选的自动批准"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-04T12:00:06+08:00"
sources: [{"title": "Pi Bot v0.1.3", "url": "https://github.com/w01fb0ss/PiBot/releases/tag/v0.1.3"}]
---
<p lang="zh-CN">Pi Bot 12 月 3 日发布的 v0.1.3 给命令审批卡加了「这一轮都允许」。单次批准只放行眼前的请求，新选项会放行同一轮内后续的同类操作。项目发布说明称，Codex 和 Claude Code 等外部 Agent 的请求也会按 Pi Bot 的权限规则判断。</p>

<p lang="en">Pi Bot v0.1.3, released December 3, adds an “allow for this round” option to command approval cards. A one-time approval covers the current request. The new option also covers subsequent operations of the same kind in that round. The project’s release notes say Pi Bot applies its permission rules to requests from external agents such as Codex and Claude Code.</p>

<p lang="zh-CN">派活卡片还有一个「这个任务里的操作自动批准」选项，默认勾选，作用范围是整个任务。开启后仍可能收到审批请求，譬如外部 Agent 切换到「不询问」模式前，Pi Bot 仍会要求你确认。想继续逐次审阅请求，可以在派活前先取消这项。离开电脑后，已配对的 Android 应用可以远程处理审批。v0.1.3 发布时还没有 iOS 安装包，项目 README 也注明 macOS 和 Windows 的桌面发布包尚未签名。<a href="https://github.com/w01fb0ss/PiBot/releases/tag/v0.1.3">官方发布说明</a></p>

<p lang="en">The task assignment card has a separate checkbox that automatically approves operations for the whole task. It’s checked by default. Pi Bot can still ask for approval with that setting on, as it does before an external agent switches to “don’t ask” mode. Clear it before assigning the task if you want to keep reviewing requests individually. A paired Android app can handle approvals while you’re away from the computer. An iOS installer was still pending when v0.1.3 shipped, and the project README says the macOS and Windows releases are unsigned. <a href="https://github.com/w01fb0ss/PiBot/releases/tag/v0.1.3">Official release notes</a></p>
