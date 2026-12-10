---
category: "coding"
summaryEn: "The project’s PC startup command enables LAN and proxy flags. With cross-device access open, a signed-in device can approve commands that run on the host."
summaryZh: "ACC Studio 的 PC 启动方式会启用 LAN 和代理参数。开放跨设备访问后，已登录设备可审批在主机上执行的命令。"
tags: ["self-hosting", "coding-agents", "permissions"]
titleEn: "ACC Studio lets signed-in devices approve commands on the host PC"
titleZh: "ACC Studio 开放跨设备访问后，已登录设备可以审批主机命令"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-11T00:00:53+08:00"
sources: [{"title": "timmy518/acc-studio", "url": "https://github.com/timmy518/acc-studio"}]
---
<p lang="zh-CN">ACC Studio 把 Claude Code、Codex 和 Antigravity 的命令行会话放到同一个自托管网页里，并为每轮交互保留记录。它的 README 特意标出一个启动细节：<code>npm run start:pc</code> 总会带上 <code>--lan --proxy</code>。按文档，当服务开放给其他设备时，已登录设备可以向运行 Agent 的电脑发请求，也能在网页里点选 Safe 模式的审批卡片。</p>

<p lang="en">ACC Studio puts the Claude Code, Codex, and Antigravity CLIs in one self-hosted browser interface and keeps a record of each turn. Its README flags a detail in the startup command. <code>npm run start:pc</code> always passes <code>--lan --proxy</code>. When the service is opened to other devices, the documentation says signed-in devices can send requests to the computer running the agents and click Safe-mode approval cards in the browser.</p>

<p lang="zh-CN">Auto 模式下，模型可以跳过确认直接在主机上运行命令。选 Safe 时，确认仍可能由另一台已登录设备完成。如果打算在共用开发机上开放跨设备访问，先确认哪些人能使用这些已登录设备，再选启动方式和权限模式。本文依据 README，项目公开截图使用模拟 CLI，本文未运行服务。<a href="https://github.com/timmy518/acc-studio">ACC Studio 仓库</a></p>

<p lang="en">In Auto mode, the model can run commands on the host without waiting for approval. In Safe mode, another signed-in device can still provide that approval. If you’re considering cross-device access on a shared development machine, check who can use those signed-in devices before choosing a startup method and permission mode. This coverage is based on the README. The project’s screenshots use a simulated CLI, and we did not run the service. <a href="https://github.com/timmy518/acc-studio">ACC Studio repository</a></p>
