---
category: "coding"
summaryEn: "GitHub’s Cypress connector is in public preview. Connect it from the Copilot app or CLI to inspect Cypress Cloud failures alongside the code you’re debugging."
summaryZh: "Cypress 连接器进入公开预览。在 Copilot 应用或 CLI 中接入后，可以一边查看 Cypress Cloud 的失败结果，一边排查相关代码。"
tags: ["github-copilot", "cypress-cloud", "mcp", "testing"]
titleEn: "Copilot can now look up Cypress Cloud test failures"
titleZh: "Copilot 现在能直接查看 Cypress Cloud 的测试失败结果"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-04T22:00:15+08:00"
sources: [{"title": "Connect Azure DevOps, Trello, Cypress, and more to Copilot", "url": "https://blog.github.com/changelog/2026-12-03-connect-azure-devops-trello-cypress-and-more-to-copilot"}]
---
<p lang="zh-CN">Cypress Cloud 里的测试一旦失败，现在可以把失败结果直接带进 Copilot 的排查会话。GitHub 在 12 月 3 日宣布，Cypress 是此次进入公开预览的 17 个新连接器之一。这些连接器是经过 GitHub 验证的 MCP 服务器，让 Copilot 能访问已连接的服务。</p>

<p lang="en">When a test fails in Cypress Cloud, you can now pull the failure details into the Copilot session where you’re debugging the code. GitHub announced on December 3 that Cypress is one of 17 new connectors in public preview. The connectors are GitHub-verified MCP servers that let Copilot access connected services.</p>

<p lang="zh-CN">在 Copilot 应用里，打开 Customize，找到 Cypress 并选择 Connect。在 Copilot CLI 里，运行 <code>/mcp</code>，切到 Connectors 标签页，再选择 Cypress 旁的 Connect。连好后，可以从一条具体的失败开始，让 Copilot 查看 Cypress Cloud 里的结果，再在同一会话里检查相关代码。</p>

<p lang="en">In the Copilot app, open Customize, find Cypress, and select Connect. In Copilot CLI, run <code>/mcp</code>, switch to the Connectors tab, and select Connect next to Cypress. Once connected, pick a specific failure and ask Copilot to inspect the Cypress Cloud result, then look at the relevant code in the same session.</p>
