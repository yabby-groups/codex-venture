---
category: "agents"
summaryEn: "und-agentic-browser v0.1.0 starts with a lightweight engine and switches as needed. Engine choice matters for access policy too, especially when a page redirects."
summaryZh: "und-agentic-browser v0.1.0 从轻量引擎起步，按页面需要切换。选引擎时还要看访问策略能否覆盖重定向。"
tags: ["agent-browsers", "chromium", "web-reading"]
titleEn: "An agent browser that decides when to start Chromium page by page"
titleZh: "每个网页先用轻量引擎，Agent 按需启动 Chromium"
type: "open-source"
version: "v0.1.0"
verified: "2026-12-02"
status: "current"
tested: false
project: "75586bec7b08b5700d367af8b2b119f0cb2696920f8c2007ca85e50cc80b5be2"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-02T08:00:44+08:00"
sources: [{"title": "mayank-urnextdoor/und-agentic-browser", "url": "https://github.com/mayank-urnextdoor/und-agentic-browser"}]
---
<p lang="zh-CN">给 Agent 做网页摘要时，可以逐页决定要不要启动 Chromium。按维护者 mayank-urnextdoor 在 README 里的描述，und-agentic-browser v0.1.0 先用 lite 引擎处理每个页面，再按需升级至 Obscura 或 Chromium。模型拿到的是用于阅读的页面快照，引擎选择和访问策略由浏览器层处理。</p>

<p lang="en">An agent summarizing web pages can make the Chromium decision one page at a time. In maintainer mayank-urnextdoor’s description of und-agentic-browser v0.1.0, each page starts on the lite engine and can move up to Obscura or Chromium as needed. The model receives a page snapshot to read, while the browser layer handles engine selection and access policy.</p>

<p lang="zh-CN">选型时要把重定向算进访问策略的覆盖范围。维护者指出，Obscura 不会在每次重定向跳转时重新拦截，因此依赖主机限制的只读采集需要复核这部分覆盖。README 还注明 Lightpanda 集成仅用替身程序测试过，v0.1.0 尚无生产使用记录。本文依据项目文档，未验证各引擎的运行表现。<a href="https://github.com/mayank-urnextdoor/und-agentic-browser">项目仓库</a>。</p>

<p lang="en">Redirects matter when evaluating policy coverage. The maintainer says Obscura does not re-intercept each redirect hop, so read-only collection that relies on host restrictions needs to verify coverage for those requests. The README also says the Lightpanda integration was tested with a stand-in binary and v0.1.0 has no production track record. This coverage is based on the docs, without runtime testing. <a href="https://github.com/mayank-urnextdoor/und-agentic-browser">Project repository</a>.</p>
