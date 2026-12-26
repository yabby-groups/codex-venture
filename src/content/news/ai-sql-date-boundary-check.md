---
category: "coding"
summaryEn: "A reported query ran successfully but missed three appointments on the final day. Check timestamp boundaries as well as SQL syntax."
summaryZh: "一条查询成功运行，却漏掉最后一天的三条预约。审核 AI 生成的 SQL 时，也要验证时间字段的区间边界。"
tags: ["sql", "evaluation", "coding"]
titleEn: "The AI-written SQL ran, but missed three appointments"
titleZh: "AI 写的 SQL 跑通了，却漏掉三条预约"
type: "workflows"
version: "Author-reported Qwen3.5-4B fine-tuning example, published 2026-12-25"
verified: "2026-12-26"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-26T12:06:30+08:00"
sources: [{"title": "I fine-tuned a 4B model to decide before it writes SQL", "url": "https://dev.to/kushan_dev/i-fine-tuned-a-4b-model-to-decide-before-it-writes-sql-n42"}]
---
<p lang="zh-CN">查询跑通了，157 这个结果看起来也合理，却比正确答案少了三条。Kushan 报告，其微调模型为诊所数据库生成的 SQL 用 <code>BETWEEN</code> 查询 2025 年 7 月的预约，而 <code>scheduled_at</code> 同时保存日期和时间：上限落在 7 月 31 日零点，漏掉了当天之后的三条预约。作者给出的正确结果是 160。</p>

<p lang="en">The query ran, and 157 looked plausible, but it was three short of the correct answer. Kushan reports that a fine-tuned model used <code>BETWEEN</code> for July 2025 appointments in a clinic database. Because <code>scheduled_at</code> stores both date and time, the upper bound landed at midnight at the start of July 31 and missed three later appointments that day. The author gives the correct result as 160.</p>

<p lang="zh-CN">审核 AI 写的日期查询时，先确认字段是否带时间，再检查区间两端是否包含预期记录。可以用覆盖最后一天不同时刻的测试记录验证结果；对于时间戳，常见做法是使用包含月初、排除下月月初的半开区间。还要结合数据库的时间类型和时区确认边界。</p>

<p lang="en">When reviewing an AI-written date query, first check whether the column includes a time, then check which records each endpoint includes. Test with records at different times on the last day. For timestamps, a common approach is a half-open interval that includes the start of the month and excludes the start of the next; also check the database’s time types and time zone.</p>

<p lang="zh-CN">作者还让模型在写 SQL 前选择回答、澄清或拒答：明确的问题可以查询，有歧义的问题先追问，数据库没有所需信息时则拒答。这个例子同时说明，即使前一步选择了回答，生成的查询语义仍需要验证。</p>

<p lang="en">The author also had the model choose whether to answer, clarify or refuse before writing SQL: query a clear question, ask about ambiguity, and refuse when the database lacks the needed information. The example shows why the resulting query still needs a semantic check even when answering is the right choice.</p>
