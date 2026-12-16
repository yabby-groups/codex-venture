---
category: "coding"
summaryEn: "New artifact tools let teams configure Copilot to attempt bug reproduction and attach evidence to an issue; automations can also be copied or shared."
summaryZh: "新的 artifact 工具让团队可以配置 Copilot 尝试复现 bug 并把证据附到 issue；自动化也支持复制和分享。"
tags: ["github-copilot", "automation", "issues"]
titleEn: "Copilot Automations can attach bug reproduction evidence to issues"
titleZh: "Copilot 自动化可以把 bug 复现证据附到 issue"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-16T22:00:02+08:00"
sources: [{"title": "Copilot Automations: easier sharing and new tools", "url": "https://blog.github.com/changelog/2026-12-15-copilot-automations-easier-sharing-and-new-tools"}]
---
<p lang="zh-CN">收到带有 bug 标签的 issue 后，Copilot Automations 现在可以尝试复现问题，并把复现步骤和证据作为 artifact 附到 issue。GitHub 将此作为新工具的使用示例；实际自动化仍需配置触发条件、提示词和允许使用的工具。</p>

<p lang="en">When an issue receives a bug label, Copilot Automations can now attempt to reproduce the problem and attach reproduction steps and evidence to the issue as an artifact. GitHub presents this as an example of its new tools; an automation still needs a configured trigger, prompt, and allowed tools.</p>

<p lang="zh-CN">新增工具支持读取和写入 issue 与 pull request 的 artifact，也可用于在 PR 准备审查时测试浏览器中的改动并附上结果。自动化可以复制到自己有写入权限的其他仓库，或通过链接分享；链接保存的是创建时的快照，之后修改自动化需要重新生成链接。</p>

<p lang="en">The new tools can read and write issue and pull request artifacts. GitHub also describes using them to test changes in a browser when a PR is ready for review and attach the results. Automations can be copied to another repository where the user has write access, or shared by link. A link captures a snapshot, so later changes require a new link.</p>
