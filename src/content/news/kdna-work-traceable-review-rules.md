---
category: "open-source"
summaryEn: "On Apple Silicon Macs, collaborators can authorize a portable .kdna file for a task and look up the source of the review criteria it brings in."
summaryZh: "在 Apple Silicon Mac 上，协作者可以授权任务使用一份可携带的 .kdna 文件，并查回任务采用的审稿规则出处。"
tags: ["macos", "collaboration", "editorial-workflows"]
titleEn: "KDNA Work lets collaborators trace shared review rules to their source"
titleZh: "用 KDNA Work 共享审稿标准，协作者可以查回出处"
type: "open-source"
version: "Apple Silicon, macOS 13.5+; README scope verified 2026-12-05"
verified: "2026-12-05"
status: "current"
tested: false
project: "b0a9697c2e9953992cac7a3c6140ce65fccd45dd57a3a4bcd9e69697ebe517d7"
editorial: {"score": 64, "tier": "standard", "audience": "adjacent"}
published: "2026-12-05T22:00:32+08:00"
sources: [{"title": "aikdna/kdna-work", "url": "https://github.com/aikdna/kdna-work"}]
---
<p lang="zh-CN">把一套审稿标准交给同事时，KDNA Work 想解决的是事后怎么查回出处。按项目 README 描述，协作者打开本地文件夹，用自己的模型开始任务，再授权加载一份可携带的 .kdna 文件。应用会把与任务相关的判断规则、适用条件和限制带进任务，并提供追溯这些规则来源的方式。</p>

<p lang="en">KDNA Work is designed for a specific wrinkle in handing review standards to a colleague: being able to look up where a rule came from after it was used. According to the project README, a collaborator opens a local folder, starts a task with their own model, and authorizes a portable .kdna file. The app brings relevant criteria, conditions, and limits into the task and provides a way to trace them back to their source.</p>

<p lang="zh-CN">手头已有 .kdna 文件的话，可以拿一篇旧稿试一轮。挑一条带适用条件的规则，看看审稿时能否查回原文，并据此判断它是否适用于这篇稿。项目提供 Apple Silicon 安装包，要求 macOS 13.5 或更高版本，代码采用 Apache-2.0 许可证。本文依据项目文档，未运行验证。<a href="https://github.com/aikdna/kdna-work">KDNA Work 项目仓库</a></p>

<p lang="en">If you already have a .kdna file, an old draft makes a useful trial. Pick a rule that applies only under certain conditions and see whether you can find its original wording during the review and decide if it applies to that draft. The project offers an Apple Silicon installer for macOS 13.5 or later and licenses its code under Apache 2.0. This write-up is based on the project documentation. We did not run the software. <a href="https://github.com/aikdna/kdna-work">KDNA Work repository</a></p>
