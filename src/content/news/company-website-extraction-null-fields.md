---
category: "coding"
summaryEn: "Cap the pages you fetch, allow nulls for missing contact details, and verify which page supports each value before it enters your company directory."
summaryZh: "给抓取设页数上限，让找不到出处的电话和地址保留空值。入库前逐字段核对页面，避免把域名经纪商的电话当成公司电话。"
tags: ["structured-outputs", "firecrawl", "data-extraction"]
titleEn: "Extracting company details from websites? Let missing fields stay null"
titleZh: "从公司网站抽取资料时，找不到出处的字段就留空"
type: "workflows"
version: "Firecrawl and OpenAI Structured Outputs workflow described on 2026-12-01"
verified: "2026-12-02"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-02T08:05:03+08:00"
sources: [{"title": "How to enrich a company from a domain (Python + LLM workflow)", "url": "https://dev.to/amiralinu/how-to-enrich-a-company-from-a-domain-python-llm-workflow-2872"}]
---
<p lang="zh-CN">公司网站上找不到电话时，公司资料表里的电话字段可以保留为 <code>null</code>。Amirali Nurmagomedov 在一篇 12 月 1 日的教程里，用 Firecrawl 抓取网页，再用 OpenAI 结构化输出提取字段。教程示例把每页送入模型的文本限制在 12,000 字符，补充页最多抓三张。先定这个上限，就能给每个域名的抓取工作量划出边界，也能预先决定该优先看联系页还是关于页。<a href="https://dev.to/amiralinu/how-to-enrich-a-company-from-a-domain-python-llm-workflow-2872">Nurmagomedov 的教程</a></p>

<p lang="en">If the pages you fetched contain no company phone number, leave the phone field as <code>null</code>. In a December 1 walkthrough, Amirali Nurmagomedov uses Firecrawl to fetch pages and OpenAI Structured Outputs to extract fields. The example caps text sent to the model at 12,000 characters per page and allows up to three supporting pages. A cap bounds the amount of fetching per domain and gives you a reason to prioritize pages such as Contact or About.</p>

<p lang="zh-CN">可以把这个流程再收紧一步。让电话和地址允许空值，请模型为每个非空字段给出抓取过的页面 URL 和原文片段。入库前检查 URL 是否在本次抓取清单中，片段是否真的出现，并确认它指的是这家公司。例如，停放域名上的号码可能属于域名经纪商，即使原文确有这个号码，公司电话也应留空。</p>

<p lang="en">Add a field-level check to that workflow. Allow nulls for phone and address, and ask the model for a fetched URL and a short quote for every populated field. Before saving the record, check that the URL was fetched, the quote appears on the page, and it refers to the company in question. A parked domain can display a real number for the domain broker. In that case, leave the company phone field empty.</p>

<p lang="zh-CN">试跑时，用一个停放域名和一个抓回来只有空壳页面的网站检查这条规则。也可以加一个只在联系页公开电话的网站，对照只抓首页和抓到联系页后的结果。两次输出可以分别是空值和带出处的号码。空值记录的是本轮抓到的材料里缺少依据，之后补抓页面时可以重查。</p>

<p lang="en">For a trial, check the rule against a parked domain and a site whose fetch returns an empty shell. Add a site that publishes its phone number only on the contact page, then compare a homepage-only fetch with one that includes that page. You should see a null in the first result and a sourced number in the second. A null records what this fetch could substantiate and gives you a field to revisit if more pages become available. <a href="https://dev.to/amiralinu/how-to-enrich-a-company-from-a-domain-python-llm-workflow-2872">Nurmagomedov’s walkthrough</a></p>
