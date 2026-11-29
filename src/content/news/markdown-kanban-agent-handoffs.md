---
category: "coding"
summaryEn: "IdeaFlowLaB’s three-file board gives a fresh coding-agent session a place to read task status. Its usefulness depends on keeping the files current."
summaryZh: "IdeaFlowLaB 用三份随代码提交的任务文件给新会话交接进度，前提是任务变动时同步维护看板。"
tags: ["coding-agents", "markdown", "git", "kanban"]
titleEn: "markdown-kanban puts coding-agent handoffs in Git"
titleZh: "markdown-kanban 用三份 Git 文件给编程 Agent 交接进度"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-11-29T10:05:01+08:00"
sources: [{"title": "IdeaFlowLaB/markdown-kanban", "url": "https://github.com/IdeaFlowLaB/markdown-kanban"}]
---
<p lang="zh-CN">重开编程 Agent 会话时，可以让它先读仓库里的任务状态。IdeaFlowLaB 的 <code>markdown-kanban</code> 把待办、进行中和已完成分到三份 Markdown 文件里，和代码一起纳入 Git 版本管理。任务从进行中移到已完成并提交后，下一次会话可以从文件读取当前状态，维护者也可以用 Git diff 回查这次移动。</p>

<p lang="en">When you start a fresh coding-agent session, you can ask it to read the task status in the repo first. IdeaFlowLaB’s <code>markdown-kanban</code> splits the backlog, work in progress, and completed tasks across three Markdown files that are versioned alongside the code. Once a move from in progress to done is committed, the next session can read the current state from disk, and a maintainer can trace the move in a Git diff.</p>

<p lang="zh-CN">这套交接方式的维护成本很具体：任务状态变了，相关文件也要跟着更新。开始采用时，可以先看进行中的条目有没有写清下一步，因为它最直接影响新会话从哪里接手。项目采用 MIT 许可。上述交接场景来自项目文档描述的文件结构，本文未运行验证。<a href="https://github.com/IdeaFlowLaB/markdown-kanban">项目仓库</a></p>

<p lang="en">The upkeep is straightforward: when a task changes state, the relevant files need updating. If you try this setup, start by checking whether the in-progress entries spell out the next action. That tells a fresh session where to pick up. The project is MIT-licensed. This handoff scenario follows from the documented file layout and was not tested for this article. <a href="https://github.com/IdeaFlowLaB/markdown-kanban">Project repository</a></p>
