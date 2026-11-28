---
category: "coding"
summaryEn: "Apfel gives shell scripts access to the Mac’s on-device model and lets them request JSON with a defined schema. A single short record is a practical starting point before trying larger inputs."
summaryZh: "Apfel 让 shell 脚本调用 Mac 上的模型，并按指定结构输出 JSON。可以先用一条短记录验证字段提取，再考虑处理更长的输入。"
tags: ["apfel", "apple-intelligence", "macos", "shell", "json"]
titleEn: "Apfel turns short notes into JSON with the Mac’s built-in model"
titleZh: "Apfel 把 Mac 自带模型接进 shell 管道，从短文本提取 JSON"
type: "insights"
version: "1.20.0"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-11-29T04:01:29+08:00"
sources: [{"title": "Show HN: Apfel – The free AI already on your Mac", "url": "https://apfel.franzai.com/"}]
---
<p lang="zh-CN">一条简短的工单备注可以从标准输入交给 Apfel，由 Mac 上的 Apple Intelligence 模型提取工单编号和状态，再把 JSON 送给 jq。Apfel 项目页列出了标准输入、标准输出和 <code>--schema</code>，可用来指定下游脚本要读取的字段和类型。即使输出符合结构，也值得拿原文核对字段值，再把这一步接进自动化。<a href="https://apfel.franzai.com/">Apfel 项目页</a></p>

<p lang="en">Apfel can take a short ticket note on standard input, use the Mac’s Apple Intelligence model to extract the ticket ID and status, and send the resulting JSON to jq. The project page documents standard input, standard output, and <code>--schema</code>, which lets you specify the fields and types your downstream script expects. Even when the output matches the schema, check the field values against the original note before wiring the step into an automation. <a href="https://apfel.franzai.com/">Apfel project page</a></p>

<p lang="zh-CN">项目页列出的运行要求是 Apple Silicon、macOS Tahoe 和已启用的 Apple Intelligence。Apfel 调用设备上的模型，无需另行下载模型或配置 API 密钥。可以先拿一条短记录试用。若要处理整份日志，先查看对应芯片和系统的上下文上限。项目页将 macOS 27 上的上下文窗口列为 M1/M2 的 4,096 token 和 M3 及更新芯片的 8,192 token。本文依据项目文档撰写，未运行 Apfel 或测量它能处理多大的日志。</p>

<p lang="en">The project page lists Apple Silicon, macOS Tahoe, and Apple Intelligence enabled as requirements. Apfel uses the on-device model without a separate model download or an API key. Start with a single short record. Before feeding it an entire log, check the context limit for your chip and OS version. For macOS 27, the project lists 4,096 tokens on M1 and M2 and 8,192 on M3 and newer chips. This article draws on the project documentation. We did not run Apfel or measure how much log text it can handle.</p>
