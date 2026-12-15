---
category: "coding"
summaryEn: "Substrate routes tester feedback to a local coding agent, with approval for initial requests and a different rule for follow-ups."
summaryZh: "Substrate 将测试反馈转交本地编码 Agent；首次请求和已批准对话中的后续消息适用不同的审批规则。"
tags: ["coding-agents", "testing", "feedback"]
titleEn: "Substrate puts an approval step between testers and a local coding agent"
titleZh: "测试反馈直达本地编码 Agent，Substrate 在中间加了一道审批"
type: "insights"
version: "Project documentation as of 2026-12-15"
verified: "2026-12-15"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-15T16:05:29+08:00"
sources: [{"title": "Show HN: Substrate, have your testers talk to your local agent", "url": "https://substrate.gliph.sh/"}]
---
<p lang="zh-CN">测试者发现问题后，可以通过自己的 AI 助手把文字和截图交给 Substrate，再由开发者批准转发给本机编码 Agent。项目页面称，本机中继连接到服务后，会把消息输入 Herdr 窗格；测试者随后可以收到进度、问题和准备复测的通知。</p>

<p lang="en">When a tester finds a problem, Substrate lets them send text and screenshots through their own AI assistant for a developer to approve before the request reaches a local coding agent. The project says a relay on the developer’s machine connects to the service and types the message into a Herdr pane; the tester can then receive progress updates, questions, and a notice when a fix is ready to retest.</p>

<p lang="zh-CN">审批边界值得留意：开发者可以先改写请求；已批准对话中的后续消息会直接转发，Agent 认为属于新工作的内容则会重新送审。开启自动中继会跳过审批。项目作者在介绍中称，目前理想组合需要 Mac、Herdr 和 Claude。以上流程来自<a href="https://substrate.gliph.sh/">项目说明</a>和作者介绍，编辑部未实际运行。</p>

<p lang="en">The approval boundary matters. Developers can rewrite a request first; follow-ups in an approved conversation go straight through, while the agent sends items it considers new work back for approval. Auto relay skips approval. In the introduction, the project’s author says the ideal setup currently needs a Mac, Herdr, and Claude. This description comes from the <a href="https://substrate.gliph.sh/">project page</a> and the author’s account; we did not run it.</p>
