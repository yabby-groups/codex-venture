---
category: "agents"
summaryEn: "Nabitab proposes using an existing Chrome login for agent tasks, with visible debugging and consequences for the real account."
summaryZh: "Nabitab 让智能体使用现有 Chrome 登录状态，同时也让真实账号承担操作记录和浏览器控制限制。"
tags: ["nabitab", "chrome", "browser-agents"]
titleEn: "Nabitab gives agents an existing Chrome login—and its account history"
titleZh: "让智能体使用已登录的 Chrome，操作也会留在真实账号"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-21T16:00:04+08:00"
sources: [{"title": "teach97/nabitab", "url": "https://github.com/teach97/nabitab"}]
---
<p lang="zh-CN">让 AI 操作已经登录的 Chrome，可以省去重新建立登录状态的步骤，但操作也会留在真实账号里。<a href="https://github.com/teach97/nabitab">Nabitab</a> 的 README 提醒，浏览历史、已读回执和推荐等都会受到影响；它通过 Chrome 扩展和本机辅助程序连接智能体。</p>

<p lang="en">Letting an AI agent use a Chrome session that is already signed in can avoid setting up the login again, but its actions also affect the real account. <a href="https://github.com/teach97/nabitab">Nabitab</a>’s README warns that history, read receipts and recommendations can reflect those actions. The project connects agents through a Chrome extension and a local helper.</p>

<p lang="zh-CN">项目文档列出的平台是 Windows 10 和 11，以及测试版 macOS。控制标签页时 Chrome 会显示调试提示；如果窗口被完全遮挡且未使用推荐的 Chrome 标志，工具可能退回使用不可信的 DOM 事件，并在结果中说明。这是对项目文档的介绍，尚未实际运行。</p>

<p lang="en">The documented platforms are Windows 10 and 11, plus macOS in beta. Chrome displays a debugging banner while a tab is controlled. If a window is fully covered and the recommended Chrome flag is absent, the tool may fall back to untrusted DOM events and report that in its result. This account is based on the project documentation; we have not run it.</p>
