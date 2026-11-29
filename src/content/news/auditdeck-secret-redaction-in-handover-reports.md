---
category: "coding"
summaryEn: "AuditDeck’s creator describes masking credential matches before they enter audit findings. A dummy credential can help you check whether the handover files your own scanner produces still carry the full value."
summaryZh: "AuditDeck 作者介绍了如何在审计结果生成前遮盖命中的凭据。交接前，可以用一条假凭据检查自己的扫描工具会不会把完整值带进交付文件。"
tags: ["auditdeck", "secret-scanning", "code-audit", "client-handover"]
titleEn: "Could your client audit PDF leak the credential it just found?"
titleZh: "客户审计 PDF 会不会把刚发现的密钥再泄露一次？"
type: "workflows"
version: "AuditDeck author write-up, 2026-11-29"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-11-29T18:02:08+08:00"
sources: [{"title": "Building a Zero-Dependency Client Codebase Auditor & 3-Page Native PDF Generator in TypeScript (CLI + Official MCP Server)", "url": "https://dev.to/danielneuron/building-a-zero-dependency-client-codebase-auditor-3-page-native-pdf-generator-in-typescript-cli-36fh"}]
---
<p lang="zh-CN">代码审计本来是为了找出泄露的密钥。如果扫描器把命中的原文写进结果，发给客户的交接 PDF 就可能成为新的泄露渠道。AuditDeck 的作者 danielneuron 在 2026 年 11 月 29 日介绍了这个面向本地 Git 仓库的审计和 PDF 生成工具。据作者描述，扫描器在命中密钥模式时就做遮盖，随后才创建审计结果对象。这样，读取该对象的报告步骤一开始拿到的就是遮盖后的值。<a href="https://dev.to/danielneuron/building-a-zero-dependency-client-codebase-auditor-3-page-native-pdf-generator-in-typescript-cli-36fh">作者原文</a></p>

<p lang="en">A code audit is supposed to find leaked credentials. If the scanner copies a raw match into its findings, the client handover PDF can become another way to leak it. In a November 29, 2026 write-up, AuditDeck creator danielneuron describes a tool that audits local Git repositories and generates PDFs. According to the author, the scanner masks each credential pattern match before creating the finding object, so report stages that read that object receive the masked value from the start. <a href="https://dev.to/danielneuron/building-a-zero-dependency-client-codebase-auditor-3-page-native-pdf-generator-in-typescript-cli-36fh">Original write-up</a></p>

<p lang="zh-CN">评估同类工具时，先在临时仓库里放一个符合扫描器已知匹配格式的假凭据，再确认报告里确实出现了对应的发现。用完整的假凭据检查 PDF 的可提取文本、工具提供的其他导出和扫描日志。假凭据出现在哪一处，哪一处就需要单独排查。若手头有源码，再追到创建结果对象的位置，确认写入的是遮盖后的值。本文依据作者的设计说明，未运行 AuditDeck。这个检查只覆盖本次样例以及实际查看的输出。</p>

<p lang="en">To evaluate a tool like this, put a fake credential that matches a known scanner pattern in a throwaway repository and confirm that the report contains the corresponding finding. Search for the full dummy value in the PDF’s extractable text, any other exports the tool provides, and the scan logs. Investigate each place the value turns up. If you have the source code, trace where the finding object is created and check that it stores the masked value. This workflow draws on the author’s design notes. We did not run AuditDeck. The check covers the sample you use and the outputs you inspect.</p>
