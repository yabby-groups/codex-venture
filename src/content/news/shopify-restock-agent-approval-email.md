---
category: "agents"
summaryEn: "A low unit price can lose once shipping is included. Use a Shopify restocking reference design to turn supplier quotes into an email the owner can check before approving an order."
summaryZh: "参考一个 Shopify 补货演示，把供应商、数量、单价、运费和拟下单金额写进同一封邮件，让店主能在批准前复算。"
tags: ["shopify", "procurement", "human-approval"]
titleEn: "What should a Shopify restock agent put in the approval email?"
titleZh: "Shopify 补货 Agent 要下单，审批邮件该列哪几笔账？"
blocks: [{"kind": "notice", "text": {"en": "Illustrative approval email: ESP-GASKET-58, 50 units. Supplier A quotes $8.50 per unit plus $40 shipping, for $465. Supplier B quotes $9.00 per unit plus $10 shipping, for $460. Proposed order: Supplier B, 50 units, $460 including shipping.", "zh": "审批邮件示例。ESP-GASKET-58，采购 50 件。供应商 A 报价每件 8.50 美元，运费 40 美元，合计 465 美元。供应商 B 报价每件 9.00 美元，运费 10 美元，合计 460 美元。拟下单：供应商 B，50 件，含运费 460 美元。"}, "title": {"en": "What the store owner should see before approving", "zh": "店主批准前要看到的账单"}}]
type: "workflows"
version: "Shopify reference demo, 2026-12-07"
verified: "2026-12-09"
status: "current"
tested: false
editorial: {"score": 70, "tier": "standard", "audience": "adjacent"}
published: "2026-12-09T00:02:45+08:00"
sources: [{"title": "Build an autonomous Shopify procurement agent that negotiates with suppliers by email", "url": "https://dev.to/dhanushreddy29/build-an-autonomous-shopify-procurement-agent-that-negotiates-with-suppliers-by-email-3c0l"}]
---
<p lang="zh-CN">补货 50 件时，单价便宜 0.50 美元只省下 25 美元。运费只要多出 25 美元以上，这份报价的总额就更高。Dhanush Reddy 在 2026 年 12 月 7 日发表的参考方案中，把这笔账放在 Shopify 补货流程的审批环节。库存触发低库存通知后，Agent 并行向已批准的供应商询价，按单价乘数量再加运费比较报价，随后等店主回复批准才发采购单。<a href="https://dev.to/dhanushreddy29/build-an-autonomous-shopify-procurement-agent-that-negotiates-with-suppliers-by-email-3c0l">Dhanush Reddy 原文</a></p>

<p lang="en">On a 50-unit reorder, a $0.50 discount per unit saves $25. If shipping costs more than $25 extra, that quote comes out higher overall. Dhanush Reddy’s December 7, 2026 reference design puts that calculation in the Shopify restock approval. A low-stock notification starts the workflow, and the agent asks approved suppliers for quotes in parallel. It compares unit price times quantity plus shipping, then waits for the owner’s approval before sending the purchase order. <a href="https://dev.to/dhanushreddy29/build-an-autonomous-shopify-procurement-agent-that-negotiates-with-suppliers-by-email-3c0l">Dhanush Reddy’s write-up</a></p>

<p lang="zh-CN">审批邮件应给每家供应商用同样的字段列账，并单独写明拟下单的供应商、商品、数量和含运费总额。运费缺失时，标为待确认，先补齐再排序。Reddy 用虚构咖啡配件店和 50 件的补货批量说明流程。下面的报价是演算示例，便于店主和开发者一起检查邮件能否说清批准后会发出哪张采购单。</p>

<p lang="en">Use the same fields for each supplier in the approval email, then state the supplier, item, quantity, and total including shipping for the proposed order. Mark missing shipping as pending and get the amount before ranking the quote. Reddy illustrates the workflow with a fictional coffee-parts store and a 50-unit reorder. The sample prices below are for checking whether the email tells the owner and developer exactly which purchase order approval would release.</p>
