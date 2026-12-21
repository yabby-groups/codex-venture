---
category: "coding"
summaryEn: "harnessmem describes a way to preview and reconcile guidance stored by different coding agents, including conflicting package-manager rules."
summaryZh: "harnessmem 尝试整理不同编码代理保存的指导规则，并提供预览和冲突处理，帮助开发者决定是否同步。"
tags: ["coding-agents", "developer-tools", "project-rules"]
titleEn: "When coding agents disagree on project rules, harnessmem asks which one wins"
titleZh: "编码代理的项目规则打架时，harnessmem 先让人做选择"
type: "insights"
version: "README as verified 2026-12-21"
verified: "2026-12-21"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-21T20:04:54+08:00"
sources: [{"title": "Harnessmem – One memory shared by Claude Code, Codex and other agents", "url": "https://github.com/dacotacole/harnessmem"}]
---
<p lang="zh-CN">Claude Code 记住了项目使用 pnpm，换到 Codex 时却可能遇到另一套规则。harnessmem 的 README 用这个例子说明项目的用途：读取不同编码代理保存的指导信息，找出不一致之处，再把缺失的规则按各代理的格式补过去。示例中，工具发现 pnpm 与 npm 的冲突后会暂缓两条规则，并询问用户采用哪一条。</p>

<p lang="en">Claude Code may have been told to use pnpm on a project, while Codex encounters a different rule. The harnessmem README uses that example to explain its purpose: read guidance saved by different coding agents, identify disagreements, and give each agent missing rules in its own format. In the example, the tool holds back conflicting pnpm and npm rules and asks the user which is correct.</p>

<p lang="zh-CN">README 提供了只列出发现内容和预期修改、不写入文件的 dry-run，也介绍了在会话开始和结束时同步的 hooks。对交替使用多个代理的开发者来说，可以先预览再决定是否启用同步。项目要求 Node 18 或更新版本，采用 MIT 许可；上述行为来自作者的文档，本文未实际运行。<a href="https://github.com/dacotacole/harnessmem">项目仓库</a>提供完整说明。</p>

<p lang="en">The README documents a dry run that lists findings and proposed changes without writing files, as well as hooks that sync at the start and end of a session. Developers switching between agents can use that preview to decide whether to enable synchronization. The project requires Node 18 or later and is MIT-licensed. These behaviors are described by the author; we have not run the tool. The <a href="https://github.com/dacotacole/harnessmem">repository</a> has the documentation.</p>
