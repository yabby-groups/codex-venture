---
category: "coding"
summaryEn: "Mailspring describes a way to generate custom inbox plugins in the cloud and run them against locally synced mail. Here's what the authoring agent can see and where local processing fits."
summaryZh: "Mailspring 用云端 Agent 生成邮箱插件，再让插件处理本机同步的邮件。这里是生成时会分享什么、本地处理如何工作的边界。"
tags: ["mailspring", "email", "ai-agents", "privacy"]
titleEn: "Mailspring generates inbox plugins in the cloud and runs them locally"
titleZh: "用一句话定制邮箱侧栏：Mailspring 把插件生成放在云端"
type: "insights"
version: "Mailspring 2.0"
verified: "2026-12-18"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-18T12:09:22+08:00"
sources: [{"title": "Show HN: Mailspring 2.0 – Sandboxed email plugins with local AI", "url": "https://github.com/Foundry376/Mailspring/blob/master/README.md"}]
---
<p lang="zh-CN">想在收件箱旁边放一个包裹追踪侧栏，Mailspring 2.0 的做法是让用户描述需求，再由内置的云端 Agent 生成一个名为 View 的插件。项目 README 还列出了收据统计等用途；这些是项目方描述的应用场景，并非本站实测结果。</p>

<p lang="en">To put a package-tracking sidebar beside your inbox, Mailspring 2.0 lets you describe what you want and has a built-in cloud agent create a plugin called a View. The project README also suggests uses such as analyzing receipts; these are project-described scenarios, not results tested by our editors.</p>

<p lang="zh-CN">生成和运行发生在不同的地方：据项目说明，生成时 Agent 会看到对话，以及用户选择分享的邮件示例和截图；完成后的 View 则在本机处理已经同步的邮件。需要提取信息或总结邮件时，用户可以在受支持的 Mac 上使用 Apple Intelligence，或使用 Mailspring 下载的小型 Qwen 3.5 模型；也可以选择自己的 OpenRouter 密钥使用托管模型。AI 默认关闭。</p>

<p lang="en">Creation and execution happen in different places. According to the project, the authoring agent sees the conversation and any example emails or screenshots the user chooses to share. The finished View runs locally against mail already synced to the computer. For extraction or summaries, users can choose Apple Intelligence on supported Macs or a small Qwen 3.5 model downloaded by Mailspring; they can also use their own OpenRouter key for a hosted model. AI is off by default.</p>

<p lang="zh-CN">README 称，每个 View 都在独立的沙箱和会话中运行，默认不能访问网络，也不能访问文件、其他应用或其他 View。这个设计适合希望定制邮箱、同时关心数据去向的人，但这些边界来自项目方说明，并不是独立安全审计。<a href="https://github.com/Foundry376/Mailspring/blob/master/README.md">项目 README</a> 提供了 Mailspring 的官方入口和功能说明。</p>

<p lang="en">The README says each View runs in its own sandbox and session, with network access denied by default and no access to files, other apps, or other Views. That design may appeal to people who want a custom inbox while paying attention to where their data goes. These boundaries are the project's description, however, not an independent security audit. The <a href="https://github.com/Foundry376/Mailspring/blob/master/README.md">project README</a> is the official entry point and describes the features.</p>
