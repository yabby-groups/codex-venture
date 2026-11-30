---
category: "coding"
summaryEn: "LangSpan coordinates coding agents in a shared checkout. It aims to reject overlapping edits as they happen and lets each session commit just its own lines."
summaryZh: "LangSpan 协调同一检出目录里的编码 Agent，在编辑时拦截重叠改动，并让每个会话只提交自己改过的行。"
tags: ["langspan", "git", "coding-agents"]
titleEn: "LangSpan stops coding agents when their edits overlap"
titleZh: "两个编码 Agent 改到同一段代码时，LangSpan 会拦下一次编辑"
type: "open-source"
version: "README scope checked 2026-11-30"
verified: "2026-11-30"
status: "current"
tested: false
project: "29cbda7aa33fcdaa1c7689cc31a125d2ba1260851c1736570453b81979be643c"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-11-30T09:46:19+08:00"
sources: [{"title": "Langspan/LangSpan.dev", "url": "https://github.com/Langspan/LangSpan.dev"}]
---
<p lang="zh-CN">两个编码 Agent 可以在同一个文件里改不同的行。按 LangSpan 项目文档的描述，各会话能获知其他会话正在编辑的位置，编辑范围一旦重叠，LangSpan 就会拒绝这次编辑。原本可能到合并时才发现的冲突，有机会在动手时就暴露出来。</p>

<p lang="en">Two coding agents can edit different lines in the same file. According to the LangSpan documentation, sessions learn where other sessions are editing, and LangSpan rejects an edit if it overlaps. That can surface a conflict when an agent tries to make the edit, before it reaches a merge.</p>

<p lang="zh-CN">如果两个会话已经在同一文件里留下各自的改动，项目文档给出的 <code>langspan commit --mine</code> 只提交当前会话改过的行。发布平台为 macOS 和 Linux，核心代码采用 Apache 2.0 许可证。项目方的构建试验使用了独立 worktree，本文对共享检出目录的描述来自 README，未做实测。<a href="https://github.com/Langspan/LangSpan.dev">项目仓库</a></p>

<p lang="en">If both sessions have already changed different lines in the same file, the documented <code>langspan commit --mine</code> command commits only the current session’s lines. Releases target macOS and Linux, and the core uses the Apache 2.0 license. The project team’s build trials used separate worktrees. Our account of the shared-checkout behavior comes from the README and was not tested independently. <a href="https://github.com/Langspan/LangSpan.dev">Project repository</a></p>
