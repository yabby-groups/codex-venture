---
category: "coding"
summaryEn: "One long page accounted for roughly three quarters of the response tokens in AheadKit's Playwright MCP run. Use the same counting method to find repeated snapshots and check whether viewport-only output still covers the task."
summaryZh: "AheadKit 的 Playwright MCP 复跑中，一张长页面占了约四分之三的响应 token。用同样的计数方法，可以找出重复返回的长快照，再检查只返回视口内容是否够用。"
tags: ["browser-agents", "mcp", "token-counting"]
titleEn: "One long page accounted for 185,659 tokens in a Playwright MCP run"
titleZh: "Playwright MCP 的 24.4 万响应 token，一张长页面占了 18.6 万"
type: "workflows"
version: "AheadKit’s three-page, 18-call Playwright MCP run reported on 2026-11-29"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-30T18:28:52+08:00"
sources: [{"title": "Reading the Page Costs More Than Getting There", "url": "https://dev.to/aheadkit/reading-the-page-costs-more-than-getting-there-52pe"}]
---
<p lang="zh-CN">AheadKit 在三张网页上用 Playwright MCP 执行了 18 次调用，把返回的原始响应交给 tiktoken 计数，得到 243,634 个 token。光是维基百科的「网页浏览器」长文就贡献了 185,659 个，约占四分之三。AheadKit 使用的是 pilotfish 开发者公开的脚本，并沿用相同页面、步骤和计数方法。开发者此前报告的 Playwright MCP 总量是 243,743 个，两次相差 109 个。<a href="https://dev.to/aheadkit/reading-the-page-costs-more-than-getting-there-52pe">AheadKit 的原文</a></p>

<p lang="en">AheadKit counted the raw responses from 18 Playwright MCP calls across three pages with tiktoken and got 243,634 tokens. The long Wikipedia article on web browsers alone accounted for 185,659, roughly three quarters of the total. AheadKit used a script published by the developer of pilotfish, following the same steps on the same pages with the same counting method. The developer's earlier Playwright MCP run totaled 243,743 tokens, a difference of 109. <a href="https://dev.to/aheadkit/reading-the-page-costs-more-than-getting-there-52pe">AheadKit's original write-up</a></p>

<p lang="zh-CN">给自己的浏览器任务做一次同样的检查时，固定页面、操作顺序和 tokenizer 编码。逐次保存工具原始响应，记下页面、步骤和 token 数。先按页面汇总，再回看最重的页面上哪几步重复返回了长快照。这样得到的是工具响应的体积。实际进入模型的上下文用量还要看客户端怎样传递、截断和保留这些响应。</p>

<p lang="en">To audit your own browser task, keep the pages, action sequence, and tokenizer encoding fixed. Save each raw tool response alongside its page, step, and token count. Group the counts by page, then inspect the most expensive page for steps that repeatedly return long snapshots. This measures the size of the tool responses. The amount that reaches the model depends on how the client forwards, truncates, and retains them.</p>

<p lang="zh-CN">如果要试视口输出，先写下任务结束时必须拿到的信息，比如表格末尾的合计。再跑同一任务，记下目标信息是否出现在响应里、滚动查找用了多少额外调用，以及所有响应加起来有多大。这样就能判断输出缩小后，任务能否照常完成。</p>

<p lang="en">If you try viewport-only output, first write down what the task must retrieve, such as the total at the bottom of a table. Run the same task and record whether the required information appeared in the responses, how many extra calls it took to scroll and find it, and the total response size. That gives you a way to judge whether the smaller output still lets the task finish.</p>
