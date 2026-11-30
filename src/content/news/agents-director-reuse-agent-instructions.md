---
category: "coding"
summaryEn: "Agents Director lets you save shared coding-agent rules as Markdown snippets and fork independent copies for repositories with their own requirements. The desktop app is still in alpha."
summaryZh: "Agents Director 可以把多个仓库共用的编码助手指令存成 Markdown 片段，再为有特殊要求的项目派生独立副本。这款桌面应用仍处于 Alpha 阶段。"
tags: ["agents-director", "agents-md", "markdown", "coding-agents"]
titleEn: "Agents Director saves coding-agent rules as reusable snippets"
titleZh: "用 Agents Director 把共用的编码助手指令存成片段"
type: "insights"
version: "Alpha · documentation reviewed 2026-11-30"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-11-30T10:03:50+08:00"
sources: [{"title": "Show HN: Agents Director, an alpha app for assembling AGENTS.md files", "url": "https://github.com/candiun/agents-director"}]
---
<p lang="zh-CN">如果你总在几个仓库的 AGENTS.md 里重复写同一条测试约定，可以在 Agents Director 里把那一段存成可复用的片段。项目 README 把整份指令称为「蓝图」，把可单独复用的段落称为「片段」。这款桌面应用也能编辑和整理 CLAUDE.md、SKILL.md 等 Markdown 指令文件，编辑和整理时无需连接模型服务。</p>

<p lang="en">If you keep writing the same testing rule in AGENTS.md across several repositories, Agents Director gives you a place to save that paragraph as a reusable snippet. The project README calls full instruction documents “blueprints” and reusable passages “snippets.” The desktop app also handles Markdown instructions such as CLAUDE.md and SKILL.md, and editing and organizing them requires no model provider.</p>

<p lang="zh-CN">比如，几份指令都要求提交前运行相关测试，但其中一个仓库还要求跑集成测试。可以把共用约定存成片段，为有额外要求的仓库派生一份独立副本，在副本里补上那条要求，再导出到项目。这个做法能保留项目自己的改动。以后共用约定有变化，已有的独立副本也需要逐份检查。</p>

<p lang="en">Say several instruction files ask developers to run the relevant tests before committing, and one repository also requires integration tests. You can save the shared rule as a snippet, fork an independent copy for that repository, add the extra requirement to the copy, and export it to the project. That gives the repository room for its own edits. When the shared rule changes, review any independent copies as well.</p>

<p lang="zh-CN">evilmint 在 2026 年 11 月 29 日的 Show HN 帖中把项目称为 Alpha。README 提供 macOS 源码构建说明，并注明跨平台打包和桌面工作流仍在验证。本文依据公开资料整理，未运行应用。<a href="https://github.com/candiun/agents-director">官方仓库</a></p>

<p lang="en">In a November 29, 2026 Show HN post, evilmint described the project as alpha. The README provides macOS build-from-source instructions and says cross-platform packaging and desktop workflows are still being verified. This article is based on public documentation and the author’s post. We did not run the app. <a href="https://github.com/candiun/agents-director">Official repository</a></p>
