---
category: "coding"
summaryEn: "UVP’s preview points reviewers to lines in a skill before installation, while distinguishing a URL reference from an observed request."
summaryZh: "UVP 的预览工具在安装前指出 Skill 中值得复核的行，并区分网址引用与实际网络请求。"
tags: ["agent-skills", "static-analysis"]
titleEn: "A URL in a skill is a clue, not proof of a request"
titleZh: "Skill 里出现网址，值得查看，但不等于它发出了请求"
type: "insights"
version: "Essential TS standalone preview"
verified: "2026-12-15"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-15T16:05:29+08:00"
sources: [{"title": "Show HN: Static pre-install scanner for agent skills (no LLM)", "url": "https://uvp.diaporia.com/"}]
---
<p lang="zh-CN">安装第三方 Agent Skill 前，UVP 的 Essential TS 预览工具把静态检查的发现指向具体文件和行号，方便开发者回到原文判断。项目页面称，检查在本地读取 Skill，不执行其中的命令、不请求网址，也不调用模型。</p>

<p lang="en">Before installing a third-party agent skill, UVP’s Essential TS preview points static findings to specific files and lines, giving developers a place to start their own review. The project says it reads the skill locally without executing its commands, fetching URLs, or calling a model.</p>

<p lang="zh-CN">页面举了一个容易误读的例子：Skill 文本提到外部网址，值得查看上下文，却不能据此认定它已经向该地址发送数据。这个报告是示意，并非实际扫描结果；即使检查没有发现问题，也只说明工具分析过的内容，不能代替安装决定。这篇介绍基于<a href="https://uvp.diaporia.com/">项目页面</a>，编辑部未运行该工具。</p>

<p lang="en">The page illustrates an easy distinction to miss: a URL in a skill is worth examining in context, but its presence does not show that data was sent there. The report shown is illustrative, not captured scan output. Even a clean result describes only the content analyzed and cannot make the installation decision for you. This account is based on the <a href="https://uvp.diaporia.com/">project page</a>; we did not run the tool.</p>
