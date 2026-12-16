---
category: "coding"
summaryEn: "VS Code 1.149 preview users can opt into secret detection during Copilot security reviews. The scan covers reviewed changes and has an estimated per-scan credit cost."
summaryZh: "VS Code 1.149 预览版可在 Copilot 安全审查中启用密钥检测。扫描覆盖待审改动，并按次消耗 AI Credits。"
tags: ["github-copilot", "vs-code", "secret-scanning", "security-review"]
titleEn: "Copilot can check VS Code changes for passwords during security review"
titleZh: "Copilot 可在 VS Code 安全审查中检查改动里的密码"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-16T20:00:41+08:00"
sources: [{"title": "On-demand secret scanning expands to VS Code Chat", "url": "https://blog.github.com/changelog/2026-12-15-on-demand-secret-scanning-expands-to-vs-code-chat"}]
---
<p lang="zh-CN">GitHub 将按需密钥扫描扩展到了 VS Code Chat 的 Copilot harness 会话：在 VS Code 1.149 公开预览中，开发者可以让 <code>/security-review</code> 检查本次改动中可能出现的密码等无固定格式凭据。</p>

<p lang="en">GitHub has brought on-demand secret scanning to Copilot harness sessions in VS Code Chat. In the VS Code 1.149 public preview, developers can use <code>/security-review</code> to check the changes under review for credentials without a recognizable format, such as passwords.</p>

<p lang="zh-CN">要试用，组织须允许预览功能；在 VS Code 设置中启用 <code>chat.copilot.securityReview.secretDetection.enabled</code>，然后在 Copilot harness 会话中运行 <code>/security-review</code>。该设置适用于新建和恢复的会话。扫描只覆盖正在审查的改动，不检查仓库历史，也不会在无关聊天请求中运行。</p>

<p lang="en">To try it, your organization must allow preview features. Enable <code>chat.copilot.securityReview.secretDetection.enabled</code> in VS Code settings, then run <code>/security-review</code> in a Copilot harness session. The setting applies to new and resumed sessions. Scanning covers the changes under review, not repository history, and does not run on unrelated chat requests.</p>

<p lang="zh-CN">目前这项检查需要主动启用。GitHub 表示，自 2027 年 1 月 29 日起，密钥扫描将在 VS Code Chat 的 Copilot harness 会话、Copilot CLI、Copilot app 和符合认证要求的 Copilot SDK 集成中，请求安全审查时默认运行。扫描使用 Secret Protection AI Credits；GitHub 估计每次审查的密钥检测部分消耗 2–10 credits，即 0.02–0.10 美元。</p>

<p lang="en">The check is currently opt-in. GitHub says that from January 29, 2027, secret scanning will run by default when a security review is requested in VS Code Chat Copilot harness sessions, Copilot CLI, the Copilot app, and Copilot SDK integrations that meet its authentication requirements. Scans use Secret Protection AI Credits; GitHub estimates that the secret-detection portion of a review consumes 2–10 credits, or $0.02–$0.10.</p>
