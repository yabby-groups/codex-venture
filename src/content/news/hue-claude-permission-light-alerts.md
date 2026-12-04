---
category: "coding"
summaryEn: "The hue-claude project uses a Hue Bridge to flash a light on turn completion or a permission prompt, then restores its previous state."
summaryZh: "hue-claude 能在回合结束或等待许可时让 Hue 灯短暂闪烁。已有 Hue Bridge 的读者可先核对系统和配对要求。"
tags: ["claude-code", "philips-hue", "notifications"]
titleEn: "Flash a Hue light when Claude Code needs permission"
titleZh: "Claude Code 等你点许可时，让 Hue 灯闪一下"
type: "insights"
version: "Documented macOS and Linux support as of 2026-12-04"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-05T04:02:02+08:00"
sources: [{"title": "Show HN: Flash your Philips Hue lights when Claude Code finishes or needs input", "url": "https://github.com/michaeldmueller/hue-claude"}]
---
<p lang="zh-CN">离开终端后，Claude Code 一轮做完了，或者正卡在权限确认上，Philips Hue 灯都可以闪一下。Michael Mueller 的 hue-claude 项目 README 演示了这两种提醒。插件通过局域网访问 Hue Bridge，用 Hue 的 signaling 接口让灯短暂闪烁，随后恢复原来的状态。<a href="https://github.com/michaeldmueller/hue-claude">项目与演示</a></p>

<p lang="en">When you step away from the terminal, a Philips Hue light can flash when Claude Code finishes a turn or needs permission. Michael Mueller’s hue-claude README demonstrates both alerts. The plugin talks to the Hue Bridge over the local network and uses Hue’s signaling API to flash the light briefly before it returns to its previous state. <a href="https://github.com/michaeldmueller/hue-claude">Project and demos</a></p>

<p lang="zh-CN">已有 Hue Bridge 的读者可以先对照运行条件。README 列出 macOS 和 Linux，要求 Bash 3.2 或以上，以及 curl 和 jq。项目从 Claude Code 的插件 marketplace 添加，初始化时需要到桥接器旁按一次实体按钮。灯闪之后，权限请求仍在 Claude Code 里处理。本文依据 README，未连接灯或桥接器测试。</p>

<p lang="en">If you already have a Hue Bridge, check the host requirements. The README lists macOS and Linux with Bash 3.2 or later, curl and jq. Setup starts in Claude Code’s plugin marketplace and requires one physical button press on the bridge. When the light flashes for a permission request, handle it in Claude Code. This write-up uses the README and does not include a test with a light or bridge.</p>
