---
category: "coding"
summaryEn: "One developer describes replacing editor-centered review with checks on behavior, tests, and agent permissions—and leaves a question about future maintainability."
summaryZh: "一位开发者分享离开编辑器后的检查方法：运行实际场景、观察测试前后变化，并限制代理权限。"
tags: ["coding-agents", "testing", "developer-workflow"]
titleEn: "What one developer checks after leaving the editor for agent apps"
titleZh: "不打开编辑器之后，一位开发者怎样检查代理的工作"
type: "insights"
version: "Author account published 2026-12-25"
verified: "2026-12-26"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-26T16:06:28+08:00"
sources: [{"title": "I stopped reading code: from VS Code to agent apps – Conjoined Triangles", "url": "https://thisisfatih.com/posts/i-stopped-reading-code-vs-code-to-agent-apps"}]
---
<p lang="zh-CN">不再盯着文件树和代码差异，并不意味着可以不检查结果。在一篇<a href="https://thisisfatih.com/posts/i-stopped-reading-code-vs-code-to-agent-apps">个人文章</a>中，作者描述自己从 VS Code 转向以聊天为中心的编码代理应用后，把注意力转到了实际行为、测试和代理权限上。</p>

<p lang="en">Moving away from file trees and diffs does not remove the need to check the result. In a <a href="https://thisisfatih.com/posts/i-stopped-reading-code-vs-code-to-agent-apps">personal account</a>, the author describes moving from VS Code to chat-centered coding agent apps and shifting attention to behavior, tests, and the agent’s permissions.</p>

<p lang="zh-CN">作者建议运行程序并尝试担心出错的输入；对于能用自然语言表述的要求，例如无权限用户应收到 403，则让代理编写测试，并亲自观察测试在修改前失败、修改后通过。作者也建议询问代理改动了什么及原因，并通过权限限制把凭据、生产数据和不可逆命令挡在代理可及范围之外。</p>

<p lang="en">The author recommends running the software with inputs likely to expose problems. For a requirement that can be stated plainly, such as an unauthorized user receiving a 403, the author suggests having the agent write a test and watching it fail before the change and pass afterward. The account also recommends asking what the agent touched and why, and using permissions to keep credentials, production data, and irreversible commands out of its reach.</p>

<p lang="zh-CN">这些是作者的个人工作方法，不是对效率或代码质量的普遍证明。实际行为和测试能提供证据，但摘录没有展示它们如何回答作者提出的另一个问题：以后是否容易修改代码。</p>

<p lang="en">These are the author’s personal practices, not a general demonstration of higher speed or code quality. Behavior and tests can provide evidence, but the available excerpt does not show how they answer another question the author raises: whether the code will be easy to change later.</p>
