---
category: "open-source"
summaryEn: "Doc2Wiki describes a review-first workflow for importing local documents into Markdown, with source records and an undo for the latest import."
summaryZh: "Doc2Wiki 提供先审阅再导入的本地文档整理流程，并记录来源、支持撤销最近一次导入。"
tags: ["codex", "markdown", "agent-skills"]
titleEn: "Doc2Wiki previews document imports before changing your Markdown library"
titleZh: "Doc2Wiki 先预览文档导入，再改动 Markdown 知识库"
type: "skills"
version: "README verified 2026-12-29"
verified: "2026-12-29"
status: "current"
tested: false
project: "dbe8ddf20d766dce29874c893aec309391c7d9f9a59749613eb611bc4a94af49"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-29T18:00:50+08:00"
sources: [{"title": "Reality361/Doc2Wiki", "url": "https://github.com/Reality361/Doc2Wiki"}]
---
<p lang="zh-CN">把本地 PDF、Word 和 PowerPoint 文件导入 Markdown 知识库之前，<a href="https://github.com/Reality361/Doc2Wiki">Doc2Wiki</a> 的 knowledge-ingestion Skill 会先列出拟议改动和转换警告，等用户批准后再执行。项目 README 称，导入会生成笔记、图片、可浏览索引和来源记录，并在完成后检查这些产物；原文件留在原处，最近一次导入也可以撤销。</p>

<p lang="en">Before importing local PDF, Word and PowerPoint files into a Markdown knowledge base, <a href="https://github.com/Reality361/Doc2Wiki">Doc2Wiki</a>’s knowledge-ingestion skill previews proposed changes and conversion warnings for approval. According to the project README, an import produces notes, images, a browsable index and source records, then checks those outputs. Original files stay in place, and the latest import can be undone.</p>

<p lang="zh-CN">项目建议在 Codex 工作区中调用该 Skill，提供源文件夹和知识库目标位置。所给安装说明适用于 Windows PowerShell 5.1 或更新版本，需要 Python 3.10 或更新版本；支持 Agent Skills 规范的客户端也可以加载该 Skill 文件夹。这些能力来自项目文档，尚无本批独立运行记录验证转换效果或回滚表现。项目采用 MIT 许可。</p>

<p lang="en">The project suggests invoking the skill in a Codex workspace with a source folder and a destination for the knowledge base. The supplied installation instructions target Windows PowerShell 5.1 or later and require Python 3.10 or later; clients supporting the Agent Skills specification can also load the skill folder. These capabilities are documented by the project, but this batch contains no independent run verifying conversion or rollback. The project is MIT licensed.</p>
