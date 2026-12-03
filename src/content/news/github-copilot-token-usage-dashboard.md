---
category: "coding"
summaryEn: "GitHub’s billing API now returns six raw token counts by model. Mark periods before collection as missing and use the downloadable usage report for older detail."
summaryZh: "GitHub 账单接口新增六项按模型细分的原始 token 计数。看板应标记采集前的缺测区间，更早的明细可回查下载报告。"
tags: ["github", "copilot", "rest-api", "billing"]
titleEn: "GitHub’s Copilot token API can return zero for missing history"
titleZh: "Copilot 用量看板遇到旧数据返回 0，先核对采集日期"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-03T08:10:43+08:00"
sources: [{"title": "Per-model token breakdown in the AI usage REST API", "url": "https://blog.github.com/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api"}]
---
<p lang="zh-CN">GitHub 在 2026 年 12 月 2 日为 AI credits 用量 REST API 加入了按模型细分的 token 计数。接看板时要先处理一个日期边界：GitHub 通常从 2026 年 12 月 1 日起采集这些计数，采集开始前接口返回 0。早期访问客户可能有部分更早的数据。画趋势图时，把确认尚未采集的区间标为缺测，避免折线跌到零。需要补看更早的明细，可以从账单设置的 AI 用量页面下载报告。</p>

<p lang="en">On December 2, 2026, GitHub added per-model token counts to its AI credit usage REST API. Check the collection window before charting them. Collection generally starts with usage on December 1, 2026, and the API returns zero for periods before collection began. Early-access customers may have some earlier data. Mark confirmed gaps as missing so the trend line doesn’t drop to zero. For older token detail, download the report from the AI usage page in billing settings.</p>

<p lang="zh-CN">新字段直接出现在企业、组织和个人用量端点的响应里，沿用已有权限和时间、用户、模型等筛选条件。Copilot Business 和 Enterprise 的管理员以及 Copilot 个人用户可查看这些计数。每条记录有六项原始计数，分别是输入、输出、图像输入、图像输出、缓存读取和缓存写入。其中缓存写入不含扩展缓存创建。原始计数未经定价或折扣调整，做成本看板时可以和实际费用分栏展示。<a href="https://blog.github.com/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api">GitHub 更新公告</a></p>

<p lang="en">The fields appear in the existing enterprise, organization, and individual usage endpoints, with the same permissions and filters for time period, user, and model. Copilot Business and Enterprise admins and Copilot individual users can access the counts. Each usage item has six raw counts covering input, output, image input, image output, cache reads, and cache writes. Cache writes exclude extended cache creation. The counts are reported before pricing or discounts, so give token volume and actual charges separate columns in a cost dashboard. <a href="https://blog.github.com/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api">GitHub changelog</a></p>
