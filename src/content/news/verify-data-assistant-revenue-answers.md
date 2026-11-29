---
category: "coding"
summaryEn: "Use the same revenue question to compare two answer designs and decide which subtotals to show and which report users can check."
summaryZh: "用同一道净营收问题走查两版答案，决定界面该展示哪些计算小计，以及用户能拿哪份报表来核对。"
tags: ["ai-data-assistants", "verification", "product-design"]
titleEn: "What should a data assistant show alongside a $4.21 million answer?"
titleZh: "数据助手答「421 万美元」，旁边该放哪些核验材料？"
type: "tutorials"
version: "内部数据助手的报表问答 / Internal data assistants for reporting"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-11-29T10:03:57+08:00"
sources: [{"title": "“It’s Hard to Eval” Is a Product Smell", "url": "https://hamel.dev/blog/posts/eval-smell"}]
---
<p lang="zh-CN">问数据助手「产品 A 上季度的净营收是多少？」，它回「421 万美元」。在 Hamel Husain 2026 年 6 月 29 日发表的文章里，这个示意值占了答案的全部。用户要确认它，得自己找数据、对口径、再算一遍。Husain 建议从分析师会怎样核对这笔数出发，把可检查的材料放到答案旁边，例如用经过审核的仪表盘或报表核对指标和中间计算。<a href="https://hamel.dev/blog/posts/eval-smell">Hamel Husain 原文</a></p>

<p lang="en">Ask a data assistant for Product A’s net revenue last quarter and it replies with $4.21 million. In Hamel Husain’s June 29, 2026 article, that illustrative figure is the entire answer. To check it, the user has to find the data, establish the metric definition, and redo the calculation. Husain suggests starting with how an analyst would verify the figure and putting that evidence next to the answer. A vetted dashboard or report, for example, gives users a way to check the metric and intermediate calculations. <a href="https://hamel.dev/blog/posts/eval-smell">Hamel Husain’s original article</a></p>

<p lang="zh-CN">把同一道题改成可核对的版本，答案旁边可以先显示产品筛选、季度的起止日期和公司采用的净营收口径。再按该口径列出实际参与计算的小计。假如退款是其中一项扣减，就展示扣减前的小计和退款金额，让用户能检查这一步怎么算到净营收。最后给出团队认可、用户有权查看的财务报表链接，并注明该对照哪个指标、选哪个产品和季度。若报表只给净额，它能用来对照总数，中间项则需要各自的可查出处。这些字段是基于原文原则提出的设计示例。</p>

<p lang="en">For a version users can check, put the product filter, the quarter’s start and end dates, and the company’s definition of net revenue beside the answer. Then show the subtotals that actually feed the calculation. If the definition deducts refunds, show the subtotal before that deduction and the refund amount so users can check the arithmetic. Link to a finance report the team trusts and the user can open, and specify which metric, product, and quarter to look up. If the report contains only the net figure, it can corroborate the total. The intermediate figures need sources of their own. These fields are a suggested design based on Husain’s principle.</p>

<p lang="zh-CN">走查时，从自己的产品里挑一条数字回答，请同事只用答案提供的材料，找出同口径的报表数字，再核算一个会影响总数的中间项。两个动作都能完成，这条回答就有了可用的核验路径。如果同事卡在季度怎么选，就补上明确的日期或报表筛选。如果总数能对上、却找不到退款小计的出处，就把该小计的来源补到计算明细里。</p>

<p lang="en">To review your own product, pick one numerical answer and ask a colleague to use the evidence it provides to find the equivalent figure in a report and recalculate one component that affects the total. If they can do both, the answer gives them a workable way to verify it. If they get stuck choosing the quarter, add explicit dates or report filters. If the total matches but they can’t trace the refund subtotal, add its source to the breakdown.</p>
