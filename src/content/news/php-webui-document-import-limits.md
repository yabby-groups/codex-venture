---
category: "open-source"
summaryEn: "The self-hosted Q&A tool uses PHP and SQLite. Its README gives teams two checks before installing: a configurable 200-page and 25 MB limit per document, and provider charges for OCR."
summaryZh: "已有 PHP 环境的小团队可以先核对两项条件：每份文档默认限 200 页和 25 MB，两项均可调整；扫描件识别按所选服务商计费。"
tags: ["php", "sqlite", "document-qa", "ocr"]
titleEn: "Can PHP WebUI handle your scanned manuals?"
titleZh: "用 PHP WebUI 做文档问答，扫描件和长手册能导入吗？"
type: "open-source"
version: "README verified 2026-12-02, PHP 8.1+"
verified: "2026-12-02"
status: "current"
tested: false
project: "a63f5e9358d068ae9ee191f2496efd985f27e67c55b78c521333ae71934bf5e7"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-02T22:00:39+08:00"
sources: [{"title": "Adel-Qusay/php-webui", "url": "https://github.com/Adel-Qusay/php-webui"}]
---
<p lang="zh-CN">如果内部手册有 240 页，或一份扫描件超过 25 MB，就得先调整 PHP WebUI 的知识库设置，才能让文件符合导入限制。Adel Qusay 的项目 README 列出了两个可调的单文档默认上限，分别是 200 页和 25 MB。</p>

<p lang="en">If your internal manual runs to 240 pages or a scanned file exceeds 25 MB, you’ll need to adjust PHP WebUI’s knowledge-base settings before the file fits its import limits. Adel Qusay’s project README lists two configurable defaults per document: 200 pages and 25 MB.</p>

<p lang="zh-CN">项目文档描述的问答流程会先给资料建索引，再结合关键词和语义搜索找出相关段落，并在回答里标注来源。扫描件还要算上光学字符识别（OCR）的费用。README 给 DeepSeek OCR 列出的费率是每 1,000 页 0.225 美元，Gemini 和兼容 OpenAI 接口的视觉模型则由各自的服务商计费。</p>

<p lang="en">The documented Q&A workflow indexes your files, combines keyword and semantic search to find relevant passages, and cites sources in its answers. For scans, factor in optical character recognition (OCR) costs. The README lists DeepSeek OCR at $0.225 per 1,000 pages and says Gemini and OpenAI-compatible vision models are billed by their respective providers.</p>

<p lang="zh-CN">部署前可以先对照现有服务器的 PHP 版本和扩展。项目要求 PHP 8.1 或更新版本、Composer 2，以及 pdo_sqlite 和 sqlite3 等扩展。数据库用 SQLite，前端省去了 Node 构建步骤。这些条件来自项目文档，导入长文档的耗时和扫描件的识别质量仍待实测。<a href="https://github.com/Adel-Qusay/php-webui">PHP WebUI 项目仓库</a></p>

<p lang="en">Before installing, check your server’s PHP version and extensions. The project requires PHP 8.1 or later, Composer 2, and extensions including pdo_sqlite and sqlite3. It uses SQLite and skips a Node frontend build. These requirements come from the project documentation. Long-document import times and scan recognition quality remain untested here. <a href="https://github.com/Adel-Qusay/php-webui">PHP WebUI project repository</a></p>
