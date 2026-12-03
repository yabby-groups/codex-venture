---
category: "coding"
summaryEn: "Give each attachment a record before extracting fields, then replay a multi-attachment email to check whether retries and failures stay traceable file by file."
summaryZh: "给每个附件先建记录，再抽取字段。用一封多附件邮件检验收件重试和单件失败能否逐个追踪。"
tags: ["ocr", "document-intake", "automation"]
titleEn: "Put every invoice attachment on the register before OCR"
titleZh: "发票 OCR 开始前，先逐个登记附件"
type: "workflows"
version: "Intake design published 2026-12-03"
verified: "2026-12-04"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "adjacent"}
published: "2026-12-04T00:00:25+08:00"
sources: [{"title": "Document Intake Pipelines That Don't Drop Files: Parsing Invoices, POs, and PDFs From Email and WhatsApp", "url": "https://dev.to/parallaxis_innovatio/document-intake-pipelines-that-dont-drop-files-parsing-invoices-pos-and-pdfs-from-email-and-49ne"}]
---
<p lang="zh-CN">一封邮件里有三张发票，抽取流程就需要三条可追踪的记录。Parallaxis Innovations 的设计先保存原始附件并计算内容哈希，也就是按文件字节生成的指纹，再为每份附件登记存储位置、来源和处理状态，之后才开始识别。这样，即使某份附件抽取失败，也能凭记录找到原件。<a href="https://dev.to/parallaxis_innovatio/document-intake-pipelines-that-dont-drop-files-parsing-invoices-pos-and-pdfs-from-email-and-49ne">原始设计说明</a></p>

<p lang="en">When an email contains three invoices, the extraction pipeline needs three traceable records. Parallaxis Innovations’ design saves each original attachment, computes a content hash from its bytes, then records its storage location, source, and processing status before extraction begins. If extraction fails on one attachment, the record still points to the original. <a href="https://dev.to/parallaxis_innovatio/document-intake-pipelines-that-dont-drop-files-parsing-invoices-pos-and-pdfs-from-email-and-49ne">Original design write-up</a></p>

<p lang="zh-CN">示例表对租户、渠道和来源引用的组合设了唯一约束。邮件的来源引用可由消息 ID 和附件序号组成。收件端重试同一条消息时，只要两项标识保持一致，就能用同一个键找到已有记录。对账时按附件查看状态，将尚待处理、抽取失败和等待人工复核的记录分别列出。</p>

<p lang="en">The example table makes the combination of tenant, channel, and source reference unique. For email, the source reference can combine the message ID with the attachment’s position. A retry of the same message can find the existing attachment record as long as both identifiers stay stable. For reconciliation, review status by attachment and surface pending work, extraction failures, and items awaiting human review.</p>

<p lang="zh-CN">验收时可以用一封含三个附件的测试邮件，重放同一收件事件，再让其中一份附件抽取失败。核对登记表是否仍只有三条记录，失败项是否能单独定位到原件，其余两份是否各有可查询的结果。这个测试覆盖的是收件流程已经看到的附件。要发现整封漏收的邮件，还得拿登记表和邮箱的收件记录核对。</p>

<p lang="en">To test the design, replay the same intake event for an email with three attachments and force extraction to fail on one. Check that the register still contains three entries, that the failed entry points to its original file, and that the other two have separately visible outcomes. This test covers attachments the intake process saw. Detecting a missing message requires comparing the register with the mailbox’s receipt history.</p>
