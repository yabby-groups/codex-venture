---
category: "open-source"
summaryEn: "MinerU’s documented skill turns scanned documents into Markdown or structured JSON with page or block citations. Its additional license conditions matter for deployment."
summaryZh: "MinerU 文档介绍了一种让 Agent 读取扫描件、输出 Markdown 或结构化 JSON 并引用原文位置的方式；部署时还需留意附加许可条件。"
tags: ["mineru", "pdf", "ocr", "agents"]
titleEn: "MinerU gives agents a way to cite scanned documents"
titleZh: "让 Agent 读取扫描件，MinerU 还能按页面和内容块引用"
type: "open-source"
version: "MinerU 4.x documentation"
verified: "2026-12-28"
status: "current"
tested: false
project: "a00764589e2321fb355587d193e837103bbf8c43abc8df4a59480b495240ad65"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-28T18:00:54+08:00"
sources: [{"title": "opendatalab/MinerU", "url": "https://github.com/opendatalab/MinerU"}]
---
<p lang="zh-CN">扫描 PDF 中的文字、表格和公式往往不能直接复制给编码 Agent。MinerU 项目提供的 Skill 将这类文档解析成 Markdown 或结构化 JSON，并支持按原始页面或内容块引用；项目也列出了 Office 文件和文档图片 OCR 的用途。</p>

<p lang="en">Text, tables and formulas in scanned PDFs are often difficult to copy into a coding agent. The MinerU project offers a skill that parses documents into Markdown or structured JSON and supports citations to original pages or blocks. Its README also lists Office files and OCR for document images as use cases.</p>

<p lang="zh-CN">按项目文档，Markdown 适合阅读，结构化 JSON 可供需要处理内容结构的工作流使用。<a href="https://github.com/opendatalab/MinerU">项目入口</a>提供 Skill 和手动安装信息；本文依据文档整理，未运行验证。手动安装所列的稳定版范围为 4.x，要求 Python 3.11 至低于 3.15。</p>

<p lang="en">Markdown is a readable output option, while structured JSON can serve workflows that need to process document structure. The <a href="https://github.com/opendatalab/MinerU">project page</a> provides skill and manual installation information. This account is based on the documentation, not a hands-on test. The documented stable 4.x installation requires Python 3.11 up to, but not including, 3.15.</p>

<p lang="zh-CN">部署前还需检查许可证：MinerU 的许可证以 Apache 2.0 为基础，但附有额外条件。面向第三方的在线服务须在界面或公开文档中醒目注明使用了 MinerU；达到许可证规定的月活跃用户或月收入门槛时，继续商用须取得单独的商业许可。</p>

<p lang="en">Check the license before deployment. MinerU’s license is based on Apache 2.0 but adds conditions: online services offered to third parties must prominently disclose their use of MinerU in the interface or public documentation, and continued commercial use requires a separate license once the stated monthly active user or revenue threshold is met.</p>
