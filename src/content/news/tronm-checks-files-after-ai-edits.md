---
category: "open-source"
summaryEn: "TRONM records digests of named files before AI edits and reports changes afterward; it does not prevent writes."
summaryZh: "TRONM 在 AI 编辑前记录指定文件的摘要，事后报告变化，但不会阻止写入。"
tags: ["coding-agents", "file-integrity", "open-source"]
titleEn: "TRONM checks whether an AI agent changed files you named"
titleZh: "AI 有没有改动指定文件？TRONM 在编辑后核对"
editorial: {"score": 65, "tier": "standard", "audience": "core"}
published: "2026-12-22T06:00:42+08:00"
sources: [{"title": "PromptAudit-SaaS/tronm", "url": "https://github.com/PromptAudit-SaaS/tronm"}]
---
<p lang="zh-CN">担心 AI 在长会话中改动了约定不能碰的文件？TRONM 的作者介绍，这个本地工具会在编辑前记录指定文件的 SHA-256 摘要，编辑后重新读取文件并报告变化。检查不调用模型，也不会阻止写入：它适合事后发现改动，需要阻止修改时仍须依靠写入权限等控制。</p>

<p lang="en">If an AI agent edits a file it was told to leave alone, TRONM is designed to reveal the change afterward. Its authors say the local tool records a SHA-256 digest of each named file before editing, then reads the files again and reports changes. The checks do not call a model or block writes, so preventing a modification still requires controls such as file permissions.</p>

<p lang="zh-CN">按照 <a href="https://github.com/PromptAudit-SaaS/tronm">项目 README</a>，TRONM 声称不收集遥测；只有使用 <code>--ask</code>，或在配置模型后点击本地页面的相关功能时，才会向用户设置的模型地址发送请求。项目采用 MIT 许可证；上述功能来自文档描述，未经实际运行验证。</p>

<p lang="en">The <a href="https://github.com/PromptAudit-SaaS/tronm">project README</a> says TRONM collects no telemetry. It says network requests are made only when using <code>--ask</code> or clicking the relevant feature in the local page after configuring a model, and then only to the model address the user sets. The project is MIT-licensed; these claims are based on its documentation and have not been tested by the editorial team.</p>
