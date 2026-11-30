---
category: "open-source"
summaryEn: "Warren isolates Chromium storage per environment and uses a single-writer lease to manage who can make changes when a person and an agent share an environment."
summaryZh: "Warren 按环境隔离 Chromium 存储，并用单写者租约约束同一环境的操作权，给人工接手和 Agent 交接提供一种明确的机制。"
tags: ["browser-agents", "browser-isolation", "human-handoff"]
titleEn: "Warren gives the person or the agent a single lease to control browser changes"
titleZh: "人和 Agent 谁来操作浏览器？Warren 用单写者租约分配操作权"
type: "open-source"
version: "Documented Apple Silicon macOS build"
verified: "2026-11-30"
status: "current"
tested: false
project: "615fffc5cd145741e6c95c1f799f6d2fdd81520181dd6ce8484c5cc6f52a7f8f"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-11-30T10:35:31+08:00"
sources: [{"title": "saywhy-dev/warren", "url": "https://github.com/saywhy-dev/warren"}]
---
<p lang="zh-CN">Warren 的 README 描述了一条浏览器操作规则：同一个环境里，人和 Agent 各有自己的空间，但同一时间只有一方持有写入租约。需要人工接手时，可以用租约明确谁有权操作，避免双方同时改动同一个环境。</p>

<p lang="en">Warren’s README describes a rule for sharing control of a browser environment. A person and an agent each have their own space, and only one can hold the write lease at a time. For a manual handoff, the lease gives both sides a way to determine who can make changes and keeps them from writing to the same environment concurrently.</p>

<p lang="zh-CN">项目文档还把 Chromium 存储隔离放在环境这一层。评估这类工作台时，可以分别确认不同任务是否应使用独立环境，以及同一任务需要接手时谁持有操作权。文档列出的 macOS 安装包面向 Apple Silicon，未签名，会触发 Gatekeeper 检查。本文依据项目文档，未运行验证。<a href="https://github.com/saywhy-dev/warren">Warren 项目仓库</a></p>

<p lang="en">The documentation also describes Chromium storage as isolated per environment. When evaluating a workbench like this, check which tasks should run in separate environments and who should hold control when a person takes over within one environment. The macOS packages listed in the docs target Apple Silicon and are unsigned, so they trigger Gatekeeper checks. This write-up is based on the project documentation. We did not run the workbench. <a href="https://github.com/saywhy-dev/warren">Warren repository</a></p>
