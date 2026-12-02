---
category: "agents"
summaryEn: "After desktop checks missed a crash on iPhone Safari, BEhive Tech wrote a review rule that budgets each live embed separately and asks for mobile measurements in the pull request."
summaryZh: "桌面检查漏掉 iPhone Safari 崩溃后，BEhive Tech 把逐个嵌入实例核算性能预算、在 PR 中记录移动端测量结果写进了 Agent 审查规则。"
tags: ["coding-agents", "web-performance", "webkit"]
titleEn: "The iPhone crash that put iframe budgets into BEhive Tech’s agent reviews"
titleZh: "iPhone 打不开文档页后，BEhive Tech 让 Agent 逐个核算 iframe 的性能预算"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-02T08:12:48+08:00"
sources: [{"title": "performance-standards", "url": "https://github.com/behivetech/bht-agent-team/blob/main/skills/performance-standards/SKILL.md"}]
---
<p lang="zh-CN">BEhive Tech 在 2026 年 11 月 28 日公开的性能审查规则里记下了一次漏检。按团队自述，文档页上的每个在线示例都在自己的 iframe 里加载了整套组件库。团队的检查全跑在桌面 Chromium 上，结果全部通过，但页面在 iPhone Safari 上崩溃。<a href="https://github.com/behivetech/bht-agent-team/blob/main/skills/performance-standards/SKILL.md">BEhive Tech 的性能审查规则</a></p>

<p lang="en">In performance review rules published on November 28, 2026, BEhive Tech describes a bug its checks missed. According to the team, every live example on a documentation page loaded the entire component library in its own iframe. All checks ran in desktop Chromium and passed. On iPhone Safari, the page crashed. <a href="https://github.com/behivetech/bht-agent-team/blob/main/skills/performance-standards/SKILL.md">BEhive Tech’s performance review rules</a></p>

<p lang="zh-CN">这份规则要求编码 Agent 遇到打包、导入、路由、在线示例、iframe 或大型依赖的变更时介入审查。逐个把 iframe、worker 和嵌入内容当作完整应用核算性能预算，检查页面是否只加载当前渲染所需的代码，以移动端 WebKit 为验收基准，并在 PR 中记录测量数字。团队还要求在 CI 中执行预算门槛。移植这条规则时，可以在 PR 模板里要求逐个列出受影响的示例、实测值和项目门槛。公开文档给出了审查要求，实际 CI 执行情况尚待核实。</p>

<p lang="en">The rules tell coding agents to review changes to bundling, imports, routes, live examples, iframes, or heavy dependencies. Give each iframe, worker, and embed its own performance budget as if it were a full application. Check that the page loads only the code it needs to render, use mobile WebKit as the acceptance baseline, and report measurements in the pull request. The team also calls for enforcing budgets in CI. To adapt the rule, ask for each affected example, its measured value, and the project’s limit in your PR template. The public document establishes the review requirements. Actual CI enforcement remains unverified.</p>
