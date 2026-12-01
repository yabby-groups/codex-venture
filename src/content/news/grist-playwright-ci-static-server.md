---
category: "coding"
summaryEn: "Grist uses a Bun static server for regular end-to-end tests. Its test notes explain how Vite Preview’s directory reads made five Playwright workers wait on the same server."
summaryZh: "Grist 的常规端到端测试改用 Bun 静态服务器。项目测试说明记录了 Vite Preview 的目录读取如何让共用服务器的五个 Playwright worker 排队。"
tags: ["playwright", "ci", "windows", "vite", "bun"]
titleEn: "Grist’s Playwright slowdown traced back to 3,100 files scanned per asset request"
titleZh: "Grist 的 Playwright 测试为何变慢？每次资源请求都要扫约 3,100 个文件"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-01T16:00:36+08:00"
sources: [{"title": "app-e2e-tests", "url": "https://github.com/grist-ai/grist/blob/main/.opencode/skills/app-e2e-tests/SKILL.md"}]
---
<p lang="zh-CN">如果 Playwright 在 Windows CI 上加载页面特别慢，可以先查静态服务器收到资源请求后做了什么。Grist 的应用端到端测试说明记录了一个具体瓶颈：在不区分文件名大小写的文件系统上，Vite Preview 每收到一次静态资源请求，就会同步读取一遍包含约 3,100 个文件的资源目录。五个 Playwright worker 共用一台静态服务器时，各 worker 的页面加载都得排队。<a href="https://github.com/grist-ai/grist/blob/main/.opencode/skills/app-e2e-tests/SKILL.md">Grist 测试说明</a></p>

<p lang="en">If Playwright pages load slowly on Windows CI, start by checking what the static server does for each asset request. Grist’s app test notes describe a specific bottleneck. On a case-insensitive filesystem, Vite Preview synchronously reads an asset directory containing about 3,100 files on every asset request. With five Playwright workers sharing one static server, page loads across the workers end up waiting in line. <a href="https://github.com/grist-ai/grist/blob/main/.opencode/skills/app-e2e-tests/SKILL.md">Grist’s test notes</a></p>

<p lang="zh-CN">Grist 的常规端到端测试现在用 Bun 静态服务器提供构建产物，并沿用 Vite Preview 的单页应用路由回退规则。性能基准仍使用 Vite Preview，以便与既有结果比较。遇到类似的慢加载，可以先确认多个 worker 是否共用服务器，再检查单个资源请求是否触发同步目录读取，最后决定要不要调整测试超时或并发。</p>

<p lang="en">Grist now serves its built app with a Bun static server for regular end-to-end tests, preserving Vite Preview’s single-page app route fallback. Its performance benchmarks still use Vite Preview to keep results comparable with earlier runs. For similar slowdowns, check whether workers share a server and whether a single asset request triggers a synchronous directory read before tuning test timeouts or parallelism.</p>
