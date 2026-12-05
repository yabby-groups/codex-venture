---
category: "agents"
summaryEn: "A public inventory of 62 automations suggests a concrete way to choose a pilot. Define its trigger, input, output, acceptance rule, and human handoff."
summaryZh: "从一份 62 项自动化的公开清单出发，用触发条件、输入、输出、验收规则和人工接手条件，挑出下周能试跑的一件事。"
tags: ["automation", "workflow-design", "acceptance-criteria"]
titleEn: "Pick one automation pilot you can check by hand"
titleZh: "挑一件能人工验收的重复工作，作为下周的自动化试点"
blocks: [{"columns": [{"en": "Field", "zh": "字段"}, {"en": "Example pilot", "zh": "试点示例"}], "kind": "facts", "rows": [[{"en": "Trigger", "zh": "触发条件"}, {"en": "Weekdays at 9 a.m.", "zh": "工作日上午 9 点"}], [{"en": "Input", "zh": "输入"}, {"en": "The current delivery status export", "zh": "当期配送状态导出表"}], [{"en": "Output", "zh": "输出"}, {"en": "A list of overdue deliveries", "zh": "逾期配送清单"}], [{"en": "Acceptance check", "zh": "验收规则"}, {"en": "Compare the listed orders with the source export and confirm each meets the agreed overdue rule.", "zh": "对照原表核对订单，确认每条都符合约定的逾期规则。"}], [{"en": "Human handoff", "zh": "人工接手"}, {"en": "Send missing or conflicting statuses to the person who owns the delivery queue.", "zh": "状态缺失或冲突时交给配送队列负责人。"}]], "title": {"en": "A worksheet for one automation pilot", "zh": "一件自动化试点的筛选表"}}]
type: "workflows"
version: "Pilot workflow adapted from December 5, 2026 author account"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-05T20:02:16+08:00"
sources: [{"title": "I Gave 62 Tasks to Machines. Here Is What Compute Actually Eats.", "url": "https://dev.to/weiwuji/i-gave-62-tasks-to-machines-here-is-what-compute-actually-eats-577k"}]
---
<p lang="zh-CN">每隔 15 分钟查一次配送状态，这项工作可以从「跟进物流」里单独拎出来。weiwuji 在公开文章中回顾了 273 天的自动化实践，自述有 62 项任务在运行，其中还有一天四次的物流报表和每五分钟一次的前端健康检查。拿这份清单找自己的试点时，可以先看哪项工作有明确的触发时点，产物又能拿原始记录核对。<a href="https://dev.to/weiwuji/i-gave-62-tasks-to-machines-here-is-what-compute-actually-eats-577k">weiwuji 的自动化清单</a></p>

<p lang="en">A delivery check every 15 minutes is a job you can pull out of a responsibility as broad as “keep an eye on logistics.” In a public account of 273 days of automation, weiwuji reports 62 tasks in operation, including four daily logistics reports and a frontend health check every five minutes. Use the inventory to look for a job of your own with a clear trigger and an output you can check against the source. <a href="https://dev.to/weiwuji/i-gave-62-tasks-to-machines-here-is-what-compute-actually-eats-577k">weiwuji’s automation inventory</a></p>

<p lang="zh-CN">把最近一周重复做过的几件事各填一行，写清何时开始、读什么、交付什么，再找一条判断做对了没有的规则。选定一件后，下一周让自动化先产出供人工核对的结果。示例表以配送逾期清单为例。除了对照列出的订单，也查一下原表里有没有漏掉的逾期项，再记录哪些异常需要人工处理。这是从作者清单延伸出的试点方法，表中的时间和规则是示例设定。</p>

<p lang="en">Take a few jobs you repeated last week and write down when each begins, what it reads, what it delivers, and how you would check the result. Pick one and have the automation produce an output for human review next week. The worksheet uses a list of overdue deliveries. Check the listed orders, then look through the source for overdue deliveries the automation missed and record the exceptions that needed a person. The pilot method is adapted from the author’s inventory. Its schedule and rules are illustrative.</p>
