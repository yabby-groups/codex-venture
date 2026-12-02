---
category: "coding"
summaryEn: "Clamoebar gives each Claude Code session a pixel icon so you can spot the one waiting for input. The README lists GNOME and COSMIC, with less testing on COSMIC."
summaryZh: "Clamoebar 用像素图标标出哪个会话正在工作、等你响应或已经完成。文档列出 GNOME 和 COSMIC，后者测试较少。"
tags: ["claude-code", "linux", "wayland"]
titleEn: "See which Claude Code session needs you from the Linux top bar"
titleZh: "瞥一眼 Linux 顶栏，就知道哪个 Claude Code 会话在等你"
type: "insights"
version: "Repository documentation reviewed December 2, 2026"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-03T04:01:36+08:00"
sources: [{"title": "Show HN: Clamoebar – Claude Code sessions as pixel amoebas in your Linux bar", "url": "https://github.com/JasonFantl/clamoebar"}]
---
<p lang="zh-CN">开着几个 Claude Code 终端时，可以先看 Linux 顶栏，再决定切回哪个。Jason Fantl 的 Clamoebar 给每个会话一个像素小图标，区分仍在工作、需要你响应和已经完成三种状态。仓库演示还展示了一个会话启动子 Agent 后，顶栏如何把它们一并显示出来。<a href="https://github.com/JasonFantl/clamoebar">项目仓库</a></p>

<p lang="en">With several Claude Code terminals open, you can check the Linux top bar before deciding which one to return to. Jason Fantl’s Clamoebar gives each session a pixel icon that shows whether it is working, needs your attention, or has finished. The repository demo also shows subagents appearing in the bar when a session starts them. <a href="https://github.com/JasonFantl/clamoebar">Project repository</a></p>

<p lang="zh-CN">想试用，先看桌面环境。README 列出 GNOME 和 COSMIC，其中 COSMIC 的测试较少。其他支持 layer-shell 的 Wayland 桌面仍待项目验证。项目采用 MIT 许可证。本文依据仓库文档和演示，未运行软件。</p>

<p lang="en">Check your desktop environment before trying it. The README lists GNOME and COSMIC, with less testing on COSMIC. Other Wayland desktops that support layer-shell remain untested by the project. Clamoebar uses the MIT license. This write-up draws on the repository documentation and demo, without hands-on testing.</p>
