---
category: "coding"
summaryEn: "A raw HTML fetch can show whether a passage is present and survives a simple text split. Crawler visits and product citations each need their own evidence."
summaryZh: "一次 HTTP 抓取能查到目标段落是否在原始 HTML 里，以及简单切分后还剩多少上下文。爬虫到访和产品引用各有对应的证据。"
tags: ["http", "html", "ai-search"]
titleEn: "What a raw HTML fetch can tell you about a claimed AI citation"
titleZh: "看到 AI 引用截图，先去原始 HTML 找那段话"
type: "workflows"
version: "Jacob Yang’s December 4, 2026 crawl method"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-05T16:03:47+08:00"
sources: [{"title": "LLM SEO: What a Single Crawl Can Prove Before Anyone Claims a Citation", "url": "https://dev.to/jacobpark/llm-seo-what-a-single-crawl-can-prove-before-anyone-claims-a-citation-92b"}]
---
<p lang="zh-CN">拿到一张 AI 回答截图，可以先找出支撑答案的那段话，再看它是否出现在目标 URL 的原始 HTML 里。Jacob Yang 在 2026 年 12 月 4 日用自己参与开发的 Tracetify 的一篇公开指南演示了这种检查。他用 Python 3.13.5 的 <code>urllib.request</code> 请求页面，关闭自动重定向，再用 Beautiful Soup 4.15.0 和 lxml 6.2.1 解析响应。<a href="https://dev.to/jacobpark/llm-seo-what-a-single-crawl-can-prove-before-anyone-claims-a-citation-92b">Jacob Yang 的抓取记录</a></p>

<p lang="en">When an AI answer screenshot arrives, pick out the passage that supports the answer and check whether it appears in the raw HTML at the URL in question. On December 4, 2026, Jacob Yang used a public guide from Tracetify, a product he works on, to demonstrate that check. He fetched the page with Python 3.13.5 and <code>urllib.request</code> with redirects disabled, then parsed the response with Beautiful Soup 4.15.0 and lxml 6.2.1. <a href="https://dev.to/jacobpark/llm-seo-what-a-single-crawl-can-prove-before-anyone-claims-a-citation-92b">Jacob Yang’s crawl write-up</a></p>

<p lang="zh-CN">检查自己的页面时，先记录请求时间、User-Agent 和 HTTP 状态码。有跳转就记下目标地址，再检查实际返回正文的页面。找到目标段落后，按标题或段落做一次简单切分，看看关键句和解释它的上下文是否还在同一段。Yang 的记录覆盖的是未经 JavaScript 渲染的响应。他还对同一 URL 发了五次请求，每次只换 User-Agent，请求结果反映的是站点对这些标识字符串的响应。</p>

<p lang="en">For your own page, record the request time, user agent, and HTTP status. If there’s a redirect, record its destination and inspect the page that actually serves the content. Once you find the passage, split the text at headings or paragraph boundaries and see whether the key sentence stays with the context that explains it. Yang’s write-up covers responses before JavaScript rendering. He also made five requests to the same URL, changing only the user agent, to inspect how the site responded to those strings.</p>

<p lang="zh-CN">审阅 AI 可见性报告时，可以按结论索要对应证据。原始响应能说明这次请求拿到了什么。确认实际爬虫到访，需要可核验身份的访问记录。确认产品在某次回答中引用了页面，则要看对应回答里的来源链接。</p>

<p lang="en">When reviewing an AI visibility report, ask for evidence that matches each claim. The raw response shows what that HTTP request received. Confirming a crawler visit calls for an access record with verifiable crawler identity. Confirming that a product cited the page in a particular answer calls for the source link in that answer.</p>
