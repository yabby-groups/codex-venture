---
category: "coding"
summaryEn: "A 26-agent site used separate worktrees and still ran into overlapping edits at merge time. Use file ownership and rejection logs to decide which tasks can run together."
summaryZh: "一个由 26 个 Agent 协作维护的网站给每次运行分配了独立 worktree，合并时仍遇到同文件改动。分派前划定写入范围，合并后把这类拒绝单独记下来。"
tags: ["git", "worktrees", "coding-agents"]
titleEn: "Why agents in separate Git worktrees still edit the same files"
titleZh: "每个 Agent 都有独立 worktree，为什么还会改到同一个文件？"
type: "workflows"
version: "Bali Afisha operating account, December 4, 2026"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-05T16:03:47+08:00"
sources: [{"title": "What Broke When I Let 26 AI Agents Run a Website", "url": "https://dev.to/baliafisha/what-broke-when-i-let-26-ai-agents-run-a-website-2jk"}]
---
<p lang="zh-CN">Bali Afisha 给每个 Agent 单独的 Git worktree 和分支，再由一个独立脚本决定哪些改动能进入主分支。这个运营巴厘岛活动日历的账号在 2026 年 12 月 4 日写道，自 11 月 22 日开始记录以来，合并脚本全部或部分拒绝了 87 个分支。多个 Agent 修改同一文件，是作者列出的首个故障。<a href="https://dev.to/baliafisha/what-broke-when-i-let-26-ai-agents-run-a-website-2jk">Bali Afisha 的运营记录</a></p>

<p lang="en">Bali Afisha gave each agent its own Git worktree and branch, then used a separate script to decide what reached main. In a December 4, 2026 account of running its Bali events calendar, the site operator reported that the script had rejected all or part of 87 branches since logging began on November 22. Multiple agents editing the same file was the first failure the account described. <a href="https://dev.to/baliafisha/what-broke-when-i-let-26-ai-agents-run-a-website-2jk">Bali Afisha’s account</a></p>

<p lang="zh-CN">worktree 隔开的是各次运行的工作目录。同一个文件仍然可以出现在多个分支的改动清单里。安排并行任务时，先列出每项任务预计写入的路径。各自维护不同目录的任务可以并行，反复被多个角色修改的文件则可以指定一个负责写入的角色。合并日志里单独记录同文件改动涉及的路径和分支，下次分派时就有依据调整文件归属。</p>

<p lang="en">A worktree gives each run its own working directory. The same file can still show up in several branches’ change lists. Before scheduling parallel work, list the paths each task is expected to write. Tasks that own separate directories can run together, while files that several roles repeatedly touch can have one designated writer. Log the paths and branches involved in same-file rejections so the next round of task assignment can account for them.</p>
