---
category: "open-source"
summaryEn: "PiMac connects an existing pi executable to a native Mac window and an installable web app through a local bridge."
summaryZh: "PiMac 通过仅在本机可达的桥接服务，把已有的 pi 可执行文件接到 macOS 原生窗口和可安装的网页应用。"
tags: ["pi", "macos", "coding-agents"]
titleEn: "PiMac adds a Mac window and web app to your existing pi agent"
titleZh: "PiMac 给已有的 pi Agent 加上 Mac 窗口和网页入口"
type: "open-source"
version: "0.3.0 (README)"
verified: "2026-12-02"
status: "current"
tested: false
project: "7f5580e9225283eb59d505d42905bae87494070feaaf9fcaa60d1ff881d8f896"
editorial: {"score": 61, "tier": "standard", "audience": "core"}
published: "2026-12-02T20:00:42+08:00"
sources: [{"title": "a2012s/PiMac", "url": "https://github.com/a2012s/PiMac"}]
---
<p lang="zh-CN">已经在终端用 pi 的开发者，可以用 PiMac 给同一个 Agent 加上 macOS 原生窗口和可安装的网页应用（PWA）。按项目 README 的说明，PiMac 用 Python 桥接 <code>pi --mode rpc</code>，通过仅在本机可达的 HTTP 和 WebSocket 接口向两种界面提供同一套字段协议。<a href="https://github.com/a2012s/PiMac">PiMac 项目与 README</a></p>

<p lang="en">PiMac gives developers who already use pi in the terminal two more ways to interact with the same agent: a native macOS window and an installable web app (PWA). According to the README, a Python bridge wraps <code>pi --mode rpc</code> and serves both interfaces over local-only HTTP and WebSocket connections using the same protocol. <a href="https://github.com/a2012s/PiMac">PiMac repository and README</a></p>

<p lang="zh-CN">README 标示的版本是 0.3.0。原生端要求 macOS 14 或更新版本，Python 端要求 3.11 或更新版本，<code>pi</code> 可执行文件需要自行安装。项目采用 MIT 许可证，文档注明当前构建使用 ad-hoc 签名，安装前可先查看仓库中的分发说明。本文依据项目文档，未安装运行。</p>

<p lang="en">The README lists version 0.3.0. The native client requires macOS 14 or later, the Python component requires 3.11 or later, and you supply the <code>pi</code> executable. The project uses the MIT license and documents ad-hoc signing for its current builds. Check the repository’s distribution notes before installing. This write-up is based on the project documentation. We did not install or run it.</p>
