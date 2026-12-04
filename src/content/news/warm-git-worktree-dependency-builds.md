---
category: "coding"
summaryEn: "Warm’s Cargo example shows one fewer package being compiled. Check your own build logs and shared-cache support before trying it."
summaryZh: "Warm 的 Cargo 示例少编译了一个包。决定要不要试，先看自己的构建日志和现有共享缓存。"
tags: ["git", "worktrees", "cargo", "build-cache"]
titleEn: "Warm cuts repeat Cargo builds across Git worktrees"
titleZh: "多个 Git worktree 重复编译依赖？Warm 的 Cargo 示例少编了一个包"
type: "insights"
version: "Project README verified 2026-12-04"
verified: "2026-12-04"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-04T12:00:48+08:00"
sources: [{"title": "Show HN: I cut build time and disk use for coding agents in Git worktrees", "url": "https://github.com/theblixguy/warm-worktrees"}]
---
<p lang="zh-CN">Warm 的 README 展示了两次 Cargo 构建。直接构建时，Cargo 编译了 <code>greeting</code> 和 <code>hello</code>。用了 Warm，示例里只编译了 <code>hello</code>。如果你让两个编码助手各用一个 Git worktree 试方案，这个差别值得留意。Worktree 让两个任务各有一份工作目录，而 Warm 要解决的是这些目录各自编译同一批依赖的问题。</p>

<p lang="en">Warm’s README shows two Cargo builds. The direct build compiles both <code>greeting</code> and <code>hello</code>. The build with Warm compiles only <code>hello</code>. If you give two coding agents separate Git worktrees to try different approaches, that’s the difference to look for. Each worktree gets its own working directory, and Warm is designed to cut the duplicate dependency builds across them.</p>

<p lang="zh-CN">先看构建系统有没有可供多个工作树使用的共享缓存，再翻一下构建日志，确认反复编译的是同一批依赖。若确实有重复工作，项目文档为 macOS 和使用 glibc 的 Linux 提供了通过 Homebrew 安装预构建包的途径。这个 Cargo 示例只展示了哪些包参与编译，节省多少时间和空间还要看自己的项目。本文依据文档，未运行。<a href="https://github.com/theblixguy/warm-worktrees">Warm 项目仓库</a></p>

<p lang="en">First check whether your build system already offers a cache that spans worktrees. Then look at your build logs to see whether those worktrees really compile the same dependencies. If they do, the project documents a prebuilt Homebrew package for macOS and Linux with glibc. The Cargo example shows which packages compile. Time and disk savings will depend on your project. This write-up is based on the documentation. We did not run Warm. <a href="https://github.com/theblixguy/warm-worktrees">Warm repository</a></p>
