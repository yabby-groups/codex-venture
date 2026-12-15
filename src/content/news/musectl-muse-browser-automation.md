---
category: "open-source"
summaryEn: "The independent beta project exposes a signed-in Muse browser session through a CLI and MCP server, letting scripts request creative assets."
summaryZh: "这个独立 beta 项目通过命令行和 MCP 接口操作已登录的 Muse 浏览器会话，让脚本请求生成创作素材。"
tags: ["meta-muse", "mcp", "browser-automation"]
titleEn: "musectl brings Muse generation to scripts through a browser session"
titleZh: "musectl 用浏览器会话把 Muse 素材生成接入脚本"
type: "open-source"
version: "0.2.0"
verified: "2026-12-15"
status: "current"
tested: false
project: "ce4a3f6bdeb96bf6569f630427e6df92db1e0d63ac933e0ae32d7ce9216d0f48"
editorial: {"score": 65, "tier": "standard", "audience": "core"}
published: "2026-12-15T20:00:43+08:00"
sources: [{"title": "ffroliva/musectl", "url": "https://github.com/ffroliva/musectl"}]
---
<p lang="zh-CN">想让脚本生成语音、图片或视频，musectl 提供了一条通过网页操作 Meta Muse 的路线：它用无头 Chromium 驱动用户已登录的 Muse 会话，同时提供命令行和 MCP 接口，供脚本或兼容 MCP 的编码 Agent 调用。</p>

<p lang="en">For scripts that need speech, images, or video, musectl offers a way to operate Meta Muse through its website. It drives a signed-in Muse session using headless Chromium and exposes both a command-line interface and an MCP server for scripts or compatible coding agents.</p>

<p lang="zh-CN">这意味着使用者需要自己的 Muse 账号，并依赖浏览器会话；项目 README 提醒账号使用受 Meta 条款约束。作者将项目标为 beta，称其独立于 Meta，并展示了 0.2.0 版本的图片和视频输出示例。这些示例是作者提供的，不能代表本站实测或保证后续网页变动后的兼容性。项目入口见 <a href="https://github.com/ffroliva/musectl">GitHub 仓库</a>，代码采用 MIT 许可证。</p>

<p lang="en">Users need their own Muse account and must rely on a browser session; the README notes that Meta’s terms apply to the account. The author labels the independent project beta and shows image and video output examples from version 0.2.0. Those are author-provided examples, not our own tests or a guarantee of compatibility after website changes. The <a href="https://github.com/ffroliva/musectl">GitHub repository</a> is available under the MIT license.</p>
