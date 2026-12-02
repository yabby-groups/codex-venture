---
category: "coding"
summaryEn: "Separate Git worktrees let agents edit in parallel. Use shared interfaces to decide what can run concurrently and which test needs to run on the merged code."
summaryZh: "Git worktree 让两个 Agent 分开改代码。按共享接口决定哪些任务能并行，以及合并后该补跑哪条测试。"
tags: ["git", "worktrees", "coding-agents", "integration-testing"]
titleEn: "Why two passing agent branches can break after a clean merge"
titleZh: "两个 Agent 分支都通过测试，为什么合并后还会坏？"
type: "workflows"
version: "Git worktree workflow based on the December 1, 2026 source"
verified: "2026-12-02"
status: "current"
tested: false
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-12-02T20:03:00+08:00"
sources: [{"title": "Git worktrees and AI agents: the workflow that scales", "url": "https://dev.to/lanekeeper/git-worktrees-and-ai-agents-the-workflow-that-scales-4dh2"}]
---
<p lang="zh-CN">一个 Agent 把 API 返回的 <code>user_id</code> 改成 <code>id</code>，另一个在报表里新增一处对 <code>user_id</code> 的读取。前者的测试期待新字段，后者的测试数据仍带旧字段，两个分支都可能通过测试。两处改动落在不同文件里，Git 甚至可能顺利合并，直到报表读到合并后的真实响应才出错。</p>

<p lang="en">One agent renames an API response field from <code>user_id</code> to <code>id</code>. Another adds a report that reads <code>user_id</code>. The first branch tests the new field, while the second still uses fixtures with the old one. Both branches can pass, and Git can merge edits in separate files cleanly. The failure surfaces when the report reads the merged API response.</p>

<p lang="zh-CN">Upwan Singh 在 Lanekeeper 的文章中演示了给每项任务建一个 Git worktree，也就是同一仓库的一个独立检出目录。派活前，先标出两个任务共同依赖的字段、函数签名或数据格式。如果报表可以沿用现有接口，就把「继续提供 <code>user_id</code>」写进两份任务说明。如果报表必须使用新字段，就先落定接口改动，再让报表任务从包含该改动的提交开始。</p>

<p lang="en">In his Lanekeeper article, Upwan Singh shows how to give each task a Git worktree, a separate checkout directory for the same repository. Before assigning work, identify any fields, function signatures, or data formats the tasks share. If the report can use the existing interface, tell both agents to preserve <code>user_id</code>. If the report needs the new field, land the API change first and start the report branch from a commit that contains it.</p>

<p lang="zh-CN">两边都交付后，先在集成分支合入改动，再跑一条让报表读取 API 实际响应的测试。保留各分支的单元测试，并检查这条集成测试是否跨过了派活时标出的边界。要是它仍从手写的固定响应取数据，旧字段就可能继续藏在那里。</p>

<p lang="en">Once both tasks are ready, combine the changes on an integration branch and run a test in which the report reads the API's actual response. Keep the branch-level unit tests and check that the integration test crosses the boundary you identified when assigning the work. A hand-written response fixture can still quietly supply the old field.</p>
