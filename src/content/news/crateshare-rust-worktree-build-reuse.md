---
category: "coding"
summaryEn: "This Cargo fork is designed to share compiled units across checkouts. Crates that embed their own paths still rebuild, and incremental reuse depends on the compiler."
summaryZh: "这个 Cargo 分支尝试让不同工作目录共享构建产物。嵌入自身路径的 crate 仍会重编译，增量数据能否复用则取决于编译器。"
tags: ["rust", "cargo", "git-worktree"]
titleEn: "What crateshare can reuse across Rust worktrees"
titleZh: "几个 Rust worktree 能用 crateshare 复用哪些构建产物？"
type: "open-source"
version: "Project README limits reviewed 2026-12-10"
verified: "2026-12-10"
status: "current"
tested: false
project: "7d764d7ff6345f38e1f6749715f8b0a7c2631dedd74b5c0f1a8d9359ea916bb3"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-10T20:00:37+08:00"
sources: [{"title": "sunflowerfa/crateshare", "url": "https://github.com/sunflowerfa/crateshare"}]
---
<p lang="zh-CN">给几个编码 Agent 各开一个 Git worktree 时，每个工作目录都可能重复编译同一批 Rust 依赖。Cargo 分支 crateshare 在文档里描述了一种做法：把编译单元的产物存进共享库，让其他检出目录按内容校验后复用。</p>

<p lang="en">Give several coding agents their own Git worktrees and each working directory may compile the same Rust dependencies. The crateshare Cargo fork documents a shared store for compiled units. Other checkouts can reuse those artifacts after verifying their contents.</p>

<p lang="zh-CN">README 列出了两个边界。把自身路径嵌进产物的 crate 仍会在每个检出目录重新编译。复用增量编译数据还要求 <code>rustc</code> 保留这些数据，文档以 1.100 和 1.95 分别作为保留和不保留的例子。本文依据文档，尚未用两个 worktree 验证实际复用的单元或节省的时间。<a href="https://github.com/sunflowerfa/crateshare">crateshare 项目仓库</a></p>

<p lang="en">The README names two limits. A crate that embeds its own path rebuilds in each checkout. Reusing incremental compilation data also depends on <code>rustc</code> preserving it, with 1.100 and 1.95 cited as examples of versions that preserve it and discard it, respectively. This write-up is based on the documentation. We did not measure which units were reused or how much time was saved across two worktrees. <a href="https://github.com/sunflowerfa/crateshare">crateshare repository</a></p>
