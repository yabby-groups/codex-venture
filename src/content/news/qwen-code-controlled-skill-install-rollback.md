---
category: "coding"
summaryEn: "Qwen Code v0.35.0 lets users explicitly install skills derived from confirmed experiences, with server-rendered content and workspace restrictions."
summaryZh: "Qwen Code v0.35.0 允许用户明确确认后安装从经验生成的 Skill，并以服务端渲染和工作区限制控制安装范围。"
tags: ["qwen-code", "skills", "agents"]
titleEn: "Qwen Code adds controlled installation and rollback for learned skills"
titleZh: "Qwen Code 为经验生成的 Skill 加入受控安装和回滚"
editorial: {"score": 66, "tier": "standard", "audience": "core"}
published: "2026-12-30T16:00:55+08:00"
sources: [{"title": "Release v0.35.0", "url": "https://github.com/QwenLM/qwen-code/releases/tag/v0.35.0"}]
---
<p lang="zh-CN">Qwen Code v0.35.0 加入了把已确认的 Event Inbox 经验草稿安装为工作区 Skill 的能力，同时提供回滚。安装需要明确确认；生成的 SKILL.md 由后台服务根据获授权工作区中的有效经验条目渲染，请求方不能自行提交 Markdown 内容或安装路径。</p>

<p lang="en">Qwen Code v0.35.0 adds a way to install drafts based on confirmed Event Inbox experiences as workspace skills, with rollback support. Installation requires explicit confirmation. The daemon renders the SKILL.md from an active experience entry in an authorized workspace; callers cannot supply their own Markdown or installation path.</p>

<p lang="zh-CN">根据合并请求，安装仅限获授权、可信的本地工作区，排除 SSH 和内部工作区。服务会阻拦凭据、私钥等敏感内容，生成的 Skill 也不会隐式获得工具、钩子、MCP 或模型权限。回滚设计会考虑文件是否已经偏离安装时的内容；发布资料没有提供足够的界面操作细节，因此这里不把它写成安装教程。</p>

<p lang="en">According to the merged pull request, installation is limited to authorized, trusted local workspaces, excluding SSH and internal workspaces. The service blocks sensitive content such as credentials and private keys, and the generated skill does not implicitly receive tool, hook, MCP, or model grants. Rollback is designed to account for file drift after installation. The supplied release material does not provide enough interface detail for an installation walkthrough.</p>
