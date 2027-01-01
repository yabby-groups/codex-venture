---
category: "coding"
summaryEn: "Quickreview places questions about individual diff lines next to local changes or GitHub pull requests in a Mac app."
summaryZh: "Quickreview 在 Mac 上把逐行追问放到本地改动或 GitHub PR 旁边，方便开发者理解代码。"
tags: ["code-review", "coding-agents", "macos"]
titleEn: "Quickreview puts questions for coding agents beside the diff"
titleZh: "看不懂 AI 写的改动？Quickreview 把追问放在 diff 旁边"
type: "insights"
version: "0.3.6"
verified: "2027-01-01"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2027-01-01T12:06:58+08:00"
sources: [{"title": "Show HN: Quick Review.Review and understand code that agents write for yourself", "url": "https://edisontrent17.github.io/quickreview"}]
---
<p lang="zh-CN">审查 AI 写的代码时，Quickreview 把追问放在具体的 diff 行旁边：开发者可以向 Claude Code、Codex 或 OpenCode 提问，再把下一步发回对话。它既展示本地改动，也支持 GitHub pull request，因此不必等到创建 PR 才开始审查。</p>

<p lang="en">Quickreview puts questions beside a specific line of a diff: a developer can ask Claude Code, Codex, or OpenCode about the change, then send the next step back to the chat. It presents both local changes and GitHub pull requests, so review can start before a PR exists.</p>

<p lang="zh-CN"><a href="https://edisontrent17.github.io/quickreview">项目页面</a>用缓存过期边界作示例，展示如何追问相等时会发生什么，以及测试是否覆盖该情况。这是页面演示，而非独立测试结果。页面所列版本为 v0.3.6，要求 macOS 11 或更新版本及 Apple Command Line Tools；页面称查看本地 diff 不发起网络调用。</p>

<p lang="en">The <a href="https://edisontrent17.github.io/quickreview">project page</a> uses a cache expiry boundary to illustrate asking what happens at the exact expiry time and whether tests cover it. That is a product demonstration, not an independently tested result. The listed version is v0.3.6, requiring macOS 11 or later and Apple Command Line Tools; the page says local diff viewing makes no network calls.</p>
