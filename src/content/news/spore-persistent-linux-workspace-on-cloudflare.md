---
category: "open-source"
summaryEn: "spore runs Linux with 64 MiB of RAM in a Cloudflare Durable Object and preserves workspace files between runs. Deployment requires a paid Workers plan, and commands get up to 30 seconds."
summaryZh: "spore 在 Cloudflare Durable Object 里运行一个有 64 MiB 内存的 Linux，并让工作文件跨调用保留。部署需要 Workers 付费计划，单条命令最长运行 30 秒。"
tags: ["spore", "cloudflare-workers", "durable-objects", "webassembly"]
titleEn: "spore gives short Linux commands a workspace that survives restarts"
titleZh: "spore 给短时 Linux 命令留了一个重启后还能用的工作目录"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-11-30T12:16:10+08:00"
sources: [{"title": "acoyfellow/spore", "url": "https://github.com/acoyfellow/spore"}]
---
<p lang="zh-CN">一个 Agent 可以先用 <code>jq</code> 整理一小份 JSON，把结果写进 <code>/workspace</code>，下次调用再接着读。spore 的 README 描述了支撑这个场景的设计：Linux 以 WebAssembly 运行在 Cloudflare Durable Object 中，<code>/workspace</code> 由 Durable Object 的 SQLite 存储支撑，文件可以在 Linux 重启或 Durable Object 被驱逐后保留。</p>

<p lang="en">An agent could use <code>jq</code> to process a small JSON file, write the result to <code>/workspace</code>, and pick it up on the next call. The spore README describes the design that makes this possible. Linux runs as WebAssembly inside a Cloudflare Durable Object, and its SQLite storage backs <code>/workspace</code> so files survive Linux restarts and Durable Object eviction.</p>

<p lang="zh-CN">部署需要 Cloudflare Workers 付费计划。项目文档列出的 Linux 内存为 64 MiB，单条命令默认限时 15 秒，最长 30 秒。这些限制让小文件转换成为可以考虑的用法，也足以筛掉需要长时间运行的大型构建。本文依据项目文档，未部署测试。<a href="https://github.com/acoyfellow/spore">项目仓库</a></p>

<p lang="en">Deployment requires a paid Cloudflare Workers plan. The project documents 64 MiB of guest RAM and a per-command timeout of 15 seconds by default, with a maximum of 30 seconds. That makes small file transformations a plausible fit and rules out long-running builds. This coverage is based on the project documentation without a test deployment. <a href="https://github.com/acoyfellow/spore">Project repository</a></p>
