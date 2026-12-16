---
category: "coding"
summaryEn: "One developer reports moving a full test suite for uncommitted changes to the cloud, cutting a run from about two minutes to 15 seconds after two days of work."
summaryZh: "一位开发者自述花两天把含未提交改动的完整验证搬到云端，单次等待从约两分钟缩至 15 秒。"
tags: ["coding-agents", "testing", "ci"]
titleEn: "A developer moved agent verification to the cloud and cut the wait to 15 seconds"
titleZh: "把 Agent 的完整验证搬到云端，一位开发者将等待缩至 15 秒"
type: "stories"
version: "2026-12-15"
verified: "2026-12-16"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-16T16:05:40+08:00"
sources: [{"title": "Minutes to 15 Seconds for 1 Cent a Run: Rebuilding CI for AI Coding Agents", "url": "https://servletcloud.github.io/blog/2026/12/15/rebuilding-ci-for-ai-coding-agents.html"}]
---
<p lang="zh-CN">每次编码 Agent 完成任务后，完整验证都要让开发者再等约两分钟。vladkorobkov 在<a href="https://servletcloud.github.io/blog/2026/12/15/rebuilding-ci-for-ai-coding-agents.html">个人项目的记录</a>中说，他花了两天重建测试流程，把验证搬到云端后，单次运行约需 15 秒、成本约 1 美分。这是他的个案自报，并非独立测试结果。</p>

<p lang="en">After a coding agent finished a task, full verification still left the developer waiting about two minutes. In an <a href="https://servletcloud.github.io/blog/2026/12/15/rebuilding-ci-for-ai-coding-agents.html">account of his personal project</a>, vladkorobkov says he spent two days rebuilding the test loop and moving verification to the cloud, bringing a run to about 15 seconds at roughly one cent. These are his reported results, not an independent test.</p>

<p lang="zh-CN">他的 <code>make verify</code> 针对当前工作区运行，包括尚未提交的改动，无需先推送 Git 或等待 CI 队列。测试范围包括单元测试、使用真实 PostgreSQL、Valkey 和兼容 S3 的 RustFS 的集成测试，以及 Chromium 上的 Playwright 测试。作者说，改造从配置 32 个云端 CPU 核心和给运行中的 Docker 容器制作快照开始，最后连调整 Python mock 的作用范围也省下了三秒。对其他项目来说，是否值得搬迁，仍要看完整测试的频率、改造时间和云端费用；这份记录没有算出两天投入的回本点。</p>

<p lang="en">His <code>make verify</code> runs against the current working tree, including uncommitted changes, without a Git push or a CI queue. The suite includes unit tests, integration tests against real PostgreSQL, Valkey and S3-compatible RustFS, and Playwright tests in Chromium. He says the work began with provisioning 32 cloud CPU cores and snapshotting live Docker containers; later, changing the scope of a Python mock saved another three seconds. Whether a move pays off elsewhere depends on verification frequency, setup time and cloud costs. His account does not calculate a break-even point for the two days of work.</p>
