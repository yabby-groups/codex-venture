---
category: "coding"
summaryEn: "After schema validation, reconcile line items and tax, then check for duplicate invoice numbers within each supplier. Send discrepancies to review before posting."
summaryZh: "发票 JSON 通过字段校验后，再用代码核对明细、小计和税额，并按供应商查重。发现差异就留到人工复核后再过账。"
tags: ["document-extraction", "invoices", "validation"]
titleEn: "Invoice JSON passes schema validation. What should you check before posting?"
titleZh: "发票 JSON 校验通过了，过账前还要查什么？"
type: "workflows"
version: "Pre-posting checks based on the Arhtattva write-up published on 2026-11-29"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "adjacent"}
published: "2026-11-30T18:28:52+08:00"
sources: [{"title": "Turning PDFs and Invoices into Structured JSON with LLMs", "url": "https://dev.to/anup-ojha/turning-pdfs-and-invoices-into-structured-json-with-llms-4c34"}]
---
<p lang="zh-CN">一张发票的数量、单价和金额都可以通过类型校验，但两条金额为 40 和 60 的明细仍可能配上一个填错的 110 小计。Anup Ojha 在介绍 Arhtattva 时给出了 Pydantic 和 Decimal 的示例，也指出了这类可以在代码里核对的会计关系。据他描述，该项目把会计单据转成结构化 JSON，再生成由用户过账的 Tally 条目。<a href="https://dev.to/anup-ojha/turning-pdfs-and-invoices-into-structured-json-with-llms-4c34">Anup Ojha 的项目记录</a></p>

<p lang="en">An invoice can pass type checks on every quantity, unit price, and amount and still pair line amounts of 40 and 60 with an incorrect subtotal of 110. In his account of building Arhtattva, Anup Ojha gives a Pydantic example using Decimal and describes accounting relationships that code can check. He says the project converts accounting documents to structured JSON and produces Tally entries for users to post. <a href="https://dev.to/anup-ojha/turning-pdfs-and-invoices-into-structured-json-with-llms-4c34">Anup Ojha's project write-up</a></p>

<p lang="zh-CN">可以把业务校验接在 schema 校验之后。先按单据适用的折扣和舍入规则汇总明细，再与对应的小计核对。税额按适用的计税基础和税率重算，遇到多税率时分别核对。最后，用财务系统里的供应商标识和发票号一起查重。不同供应商可能使用相同编号。</p>

<p lang="en">Run the business checks after schema validation. Sum line amounts using the applicable discount and rounding rules, then reconcile the result with the corresponding subtotal. Recalculate tax from the applicable tax base and rate, checking each rate separately when several apply. Finally, look for duplicates using the supplier ID in your accounting system together with the invoice number. Different suppliers can use the same number.</p>

<p lang="zh-CN">任何一项对不上，就把条目留在待复核队列里，附上原单据、抽取值和重算值。比如明细加总为 100、小计字段却是 110 时，复核人可以直接定位差额，再判断是抽取漏掉了一行，还是小计读错了。规则所需的信息缺失时，也可以按同一流程交给人工确认。</p>

<p lang="en">When a check fails, hold the entry for review with the source document, extracted values, and recalculated values. If the lines add up to 100 and the extracted subtotal is 110, the reviewer can go straight to the discrepancy and check whether extraction dropped a line or misread the subtotal. Route entries with missing inputs for these checks to the same review queue.</p>
