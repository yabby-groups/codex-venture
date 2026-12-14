---
category: "coding"
summaryEn: "Fardesk’s documentation describes an iPhone app for finding and answering Claude Code sessions across computers on a Tailscale network."
summaryZh: "Fardesk 项目提出用 iPhone 汇总并回复多台电脑上的 Claude Code 会话，但需要在每台电脑运行后台程序并配置 Tailscale。"
tags: ["claude-code", "ios", "tailscale"]
titleEn: "Fardesk puts Claude Code sessions from multiple computers on your iPhone"
titleZh: "Fardesk 把多台电脑的 Claude Code 会话汇总到 iPhone"
type: "insights"
version: "README 4.43; iOS 26; macOS 26"
verified: "2026-12-14"
status: "current"
tested: false
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-14T16:07:20+08:00"
sources: [{"title": "Show HN: Fardesk – WhatsApp for your local Claude Code tabs", "url": "https://github.com/franzenzenhofer/fardesk-open-source"}]
---
<p lang="zh-CN">离开电脑后，如果 Claude Code 正等你回复，Fardesk 的设想是让你在 iPhone 上找到那个会话并直接回答。项目文档称，它把多台电脑上的会话汇总到一个列表，在需要用户介入时提醒，并允许从手机回复。</p>

<p lang="en">When a Claude Code session needs an answer and you have stepped away from your computer, Fardesk is designed to let you find it and reply from an iPhone. Its documentation says the app gathers sessions from multiple computers into one list and alerts you when one needs attention.</p>

<p lang="zh-CN">这个方案需要在每台电脑上运行一个后台程序，并让电脑和手机接入同一个 Tailscale 网络；电脑端还需要 Claude Code。项目标示支持 iOS 26 和 macOS 26，自行构建应用需要 Mac、Xcode 和 Apple 账户。仓库入口是 <a href="https://github.com/franzenzenhofer/fardesk-open-source">Fardesk</a>。这些能力来自项目说明，尚无本次实测记录；现有资料也不足以说明各类会话状态如何显示或分别触发通知。</p>

<p lang="en">The setup requires a daemon on each computer, Claude Code on those machines, and a shared Tailscale network for the computers and phone. The project lists iOS 26 and macOS 26, and building the app yourself requires a Mac, Xcode, and an Apple account. Find it at <a href="https://github.com/franzenzenhofer/fardesk-open-source">Fardesk</a>. These capabilities come from the project documentation; we have not tested them, and the available material does not establish how each session state appears or triggers notifications.</p>
