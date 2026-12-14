---
category: "agents"
summaryEn: "A fictional SQL example shows how to trace a keyword Applio flags back to the job description and decide whether your experience supports adding it to a resume bullet."
summaryZh: "用一条模拟的 SQL 职位要求走一遍核对过程，把 Applio 标出的缺词放回原句，再判断真实经历能否支撑简历改写。"
tags: ["resume", "ats", "mcp"]
titleEn: "How to check the resume keywords Applio flags as missing"
titleZh: "拿到 Applio 的简历缺词清单后，怎么逐项核对？"
type: "tutorials"
version: "Applio developer write-up, 2026-12-13"
verified: "2026-12-14"
status: "current"
tested: false
editorial: {"score": 66, "tier": "standard", "audience": "adjacent"}
published: "2026-12-14T12:04:47+08:00"
sources: [{"title": "Most resume builders are just pretty PDF generators. Applio runs on Cloudflare W", "url": "https://dev.to/pritam_avuthu_b3855831fe0/most-resume-builders-are-just-pretty-pdf-generators-applio-runs-on-cloudflare-w-4gd5"}]
---
<p lang="zh-CN">拿到 Applio 的简历缺词清单后，先回到职位描述，找到每个词所在的原句，看看它对应哪项工作。再从简历里找一条相关经历。如果那条经历确实用到了这个技能，就写清楚你用它做了什么。如果找不到对应经历，就把这个词留在清单上。</p>

<p lang="en">When Applio flags a missing keyword, find the sentence it came from in the job description and identify the task it refers to. Then look for a relevant bullet in your resume. If you used that skill, revise the bullet to say what you did with it. If you can’t back up the keyword, leave it off your resume.</p>

<p lang="zh-CN">用 SQL 做一次模拟核对。职位原句是「使用 SQL 汇总订单数据，制作每周销售报表。」清单标出的缺词是「SQL」，而简历原句是「制作每周销售报表。」找到这条经历后，回想当时是自己用 SQL 汇总订单，还是拿到汇总好的数据后才开始做报表。只有前一种情况才适合改成「用 SQL 按周汇总订单数据，制作销售报表。」如果你拿到的是现成数据，就保留自己实际负责的报表工作。</p>

<p lang="en">Try it with a fictional SQL example. The job description says “Use SQL to summarize order data and prepare weekly sales reports.” The flagged keyword is “SQL,” and the original resume bullet reads “Prepared weekly sales reports.” Check whether you used SQL to summarize the orders yourself or started with data someone had already summarized. If you did the SQL work, you could write “Used SQL to summarize order data by week and prepare sales reports.” If you started with prepared data, keep the bullet focused on the reporting work you did.</p>

<p lang="zh-CN">开发者 Pritam Avuthu 在 2026 年 12 月 13 日的说明中写道，Applio 用关键词重合度、栏目完整性、格式问题和篇幅来计算简历分数。这个分数来自 Applio 自己的规则。Greenhouse 和 Lever 是招聘方管理申请的系统，开发者说明 Applio 未接入这两款系统。看分数时，可以把缺词和栏目、格式、篇幅分开核对。 <a href="https://dev.to/pritam_avuthu_b3855831fe0/most-resume-builders-are-just-pretty-pdf-generators-applio-runs-on-cloudflare-w-4gd5">开发者原文</a></p>

<p lang="en">In his December 13, 2026 write-up, developer Pritam Avuthu says Applio scores resumes using keyword overlap, section completeness, formatting issues, and length. The score comes from Applio’s own rules. Avuthu reports no integration with Greenhouse or Lever, two systems employers use to manage applications. When reviewing the score, check missing terms separately from section, formatting, and length issues. <a href="https://dev.to/pritam_avuthu_b3855831fe0/most-resume-builders-are-just-pretty-pdf-generators-applio-runs-on-cloudflare-w-4gd5">Developer write-up</a></p>

<p lang="zh-CN">Avuthu 把关键词提取和评分都列为公开的 MCP 工具，也就是 AI 助手可以调用的功能。只想核对职位用词时，可以从关键词提取入手。让 Applio 按职位改写简历则需要登录。本文依据开发者说明整理，未实际调用工具。</p>

<p lang="en">Avuthu lists keyword extraction and scoring as public MCP tools, functions an AI assistant can call. If you only want to check the wording against the job description, start with keyword extraction. Applio’s resume-tailoring tool requires sign-in. This walkthrough is based on the developer’s write-up and does not include a tool run.</p>
