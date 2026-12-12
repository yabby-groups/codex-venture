---
category: "coding"
summaryEn: "GitHub’s December review raised its estimate to about 4,300 internal repositories copied and connected a malicious VS Code extension release to the theft of a GitHub CLI token."
summaryZh: "GitHub 的 12 月复盘将遭复制的内部仓库数量上调至约 4,300 个，并确认一次恶意扩展发布导致员工的 GitHub CLI 令牌被盗。"
tags: ["github", "vs-code", "github-cli"]
titleEn: "GitHub’s May incident shows why a VS Code extension breach can put CLI logins at risk"
titleZh: "VS Code 扩展出事，为什么也要查 GitHub CLI 登录？"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-12-12T16:00:24+08:00"
sources: [{"title": "Update on the May 2026 GitHub security incident", "url": "https://blog.github.com/security/update-on-the-may-2026-github-security-incident"}]
---
<p lang="zh-CN">GitHub 在 12 月 10 日发布的复盘中，把 5 月事故中遭复制的内部仓库数量从约 3,800 个上调至约 4,300 个。报告作者 Alexis Wales 写道，5 月 18 日，一次恶意发布的第三方 VS Code 扩展 Nx Console 导致一名 GitHub 员工笔记本上的 GitHub CLI OAuth 令牌被盗。这枚令牌是终端里的 GitHub CLI 用来访问 GitHub 的登录凭据。</p>

<p lang="en">In its December 10 postmortem, GitHub raised its estimate of the internal repositories copied in the May incident from about 3,800 to about 4,300. Report author Alexis Wales wrote that a malicious release of Nx Console, a third-party VS Code extension, led to the theft of a GitHub CLI OAuth token from an employee’s laptop on May 18. The token is the credential the CLI uses to access GitHub from the terminal.</p>

<p lang="zh-CN">GitHub 表示，已完成对被复制数据的审查，并已通知受影响的客户。对在同一台机器上装扩展、用终端登录 GitHub 的团队，扩展出事后的排查应覆盖同机的 CLI 登录凭据。若确认工作站运行过恶意版本，把可能暴露的令牌列入撤销范围。</p>

<p lang="en">GitHub says it has completed its review of the copied data and notified affected customers. For teams that install extensions and sign in to GitHub from the terminal on the same machine, an extension incident should trigger a review of that machine’s CLI credentials. If the workstation ran the malicious release, include any potentially exposed tokens in the revocation plan.</p>
