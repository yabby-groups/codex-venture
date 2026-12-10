---
category: "agents"
summaryEn: "The Apple silicon project uses one AI session to delegate work across web and desktop apps. Web integrations depend on provider pages staying compatible."
summaryZh: "这个面向 Apple 芯片 Mac 的项目让一个 AI 会话负责跨应用派工和回收结果。网页改版可能打断交接。"
tags: ["macos", "agent-orchestration", "chrome"]
titleEn: "Native AI Coordinator hands web research off to desktop AI apps"
titleZh: "Native AI Coordinator 把网页研究结果交给桌面 AI 继续处理"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-11T00:00:53+08:00"
sources: [{"title": "hejiaz/native-ai-coordinator", "url": "https://github.com/hejiaz/native-ai-coordinator"}]
---
<p lang="zh-CN">Native AI Coordinator 想省掉的是把研究结果从网页聊天复制到另一个 AI 应用的那一步。按项目 README 的设计，一个会话负责规划，把任务交给各产品自己的会话，再读回结果决定下一步。文档举的例子是让 Gemini Deep Research 查资料，让多个聊天应用分别分析，最后交给 Claude Cowork 写一页建议。项目也描述了用文件把外部回答送回同一个 Claude Code 会话的代码工作流。</p>

<p lang="en">Native AI Coordinator is designed to handle the handoff when research from a web chat needs to reach another AI app. The project README describes a planner session that delegates to each product’s own sessions, reads their responses, and decides what to do next. One example has Gemini Deep Research gather information, several chat apps weigh the options, and Claude Cowork draft a one-page recommendation. The README also describes a coding workflow that passes outside answers back to the same Claude Code session as files.</p>

<p lang="zh-CN">文档所述的安装需要 Apple 芯片 Mac 和随附的 Chrome 扩展，macOS 构建未经 Apple 公证。网页改版可能让相应集成失灵，应用也会原样转交各产品生成的结果，事实仍需人工核对。本文依据项目文档，未运行应用或测量省下的时间。<a href="https://github.com/hejiaz/native-ai-coordinator">Native AI Coordinator 仓库</a></p>

<p lang="en">The documented setup requires an Apple silicon Mac and the bundled Chrome extension. The macOS build lacks Apple notarization. A provider’s site redesign can break its integration, and the coordinator passes along generated output as received, leaving fact-checking to the reader. This coverage is based on the project documentation, without running the app or measuring time saved. <a href="https://github.com/hejiaz/native-ai-coordinator">Native AI Coordinator repository</a></p>
