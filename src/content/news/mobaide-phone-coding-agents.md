---
category: "coding"
summaryEn: "Mobaide offers a phone or browser interface for coding agents running on your computers, with an outbound relay connection that its author says avoids SSH setup. Relay authentication and data handling remain open questions."
summaryZh: "Mobaide 为电脑上的编码代理提供手机和浏览器入口。作者称电脑主动连接中继，无需配置 SSH；中继认证和数据处理方式仍待核实。"
tags: ["coding-agents", "remote-access", "open-source"]
titleEn: "Mobaide puts computer-based coding agents within reach of your phone"
titleZh: "用手机管理电脑上的编码代理，Mobaide 省去 SSH 配置"
type: "insights"
version: "Repository README and author account, checked 2026-12-29"
verified: "2026-12-30"
status: "current"
tested: false
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-30T00:06:15+08:00"
sources: [{"title": "Show HN: Mobaide – Use coding agents on all your computers without SSH", "url": "https://github.com/syrax90/mobaide"}]
---
<p lang="zh-CN">离开电脑后，Mobaide 想让开发者继续从手机或浏览器查看和控制电脑上的编码代理。项目开发者 Pavel Timonin 在 README 中称，它支持 Windows、macOS 和 Linux，可操作 Claude Code、Codex CLI 等代理，也可运行自定义代理；项目入口是 <a href="https://github.com/syrax90/mobaide">Mobaide 仓库</a>。</p>

<p lang="en">Mobaide aims to let developers watch and steer coding agents on their computers from a phone or browser. In the README, developer Pavel Timonin says it supports Windows, macOS, and Linux, works with agents including Claude Code and Codex CLI, and can run custom agents. The project is available in the <a href="https://github.com/syrax90/mobaide">Mobaide repository</a>.</p>

<p lang="zh-CN">作者介绍，每台电脑会主动连接中继，因此无需为远程访问配置公网 IP、端口转发、VPN 或 SSH；手机端还可以查看 Git diff 和处理代理的权限请求。对管理多台电脑的开发者来说，这是一个值得了解的远程入口，但现有资料尚未说明中继的自托管、认证方式和会话数据经过中继的范围。项目采用 Apache 2.0 许可；以上功能依据作者介绍，未经本站实测。</p>

<p lang="en">The author says each computer connects outward to a relay, removing the need to configure a public IP address, port forwarding, a VPN, or SSH for remote access. The phone interface can also show Git diffs and handle agent permission requests, according to the author. That makes it a potentially useful remote entry point for developers managing several computers, although the available material does not establish whether the relay can be self-hosted, how authentication works, or which session data passes through it. The project is licensed under Apache 2.0; these features are based on the author's description and have not been tested by Codex Venture.</p>
