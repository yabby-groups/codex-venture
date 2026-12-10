---
category: "agents"
summaryEn: "Edit a shared rule in one Markdown source, regenerate role-specific context files, and inspect the changed block before sending it."
summaryZh: "在一份 Markdown 里修改共享约定，生成各角色的上下文文件，发送前可以核对具体改动的段落。"
tags: ["subagents", "markdown", "context-management"]
titleEn: "sync-ctx shows which block changed in a subagent’s instructions"
titleZh: "只改一条项目约定，sync-ctx 帮你找出该给子 Agent 更新的那一段"
type: "open-source"
version: "Project README, Node.js 24+"
verified: "2026-12-10"
status: "current"
tested: false
project: "f674a3048b5af74c83b3b56c4d4e8b54200844d943e2eebeed1f4332a018d929"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-10T20:00:37+08:00"
sources: [{"title": "altiaki257-hue/sync-ctx", "url": "https://github.com/altiaki257-hue/sync-ctx"}]
---
<p lang="zh-CN">改了一条项目约定，可以先在一份带标签的 <code>.ctx.md</code> 里改，再用 sync-ctx 生成各个子 Agent 的 Markdown 上下文文件和一份清单。维护者 tiaki 的 README 把共享前言和角色专属内容放在同一份源文件里。共享前言生成后逐字节一致，可作为提示缓存所用的相同开头。</p>

<p lang="en">When a project rule changes, you can edit it in one tagged <code>.ctx.md</code> file and let sync-ctx generate a Markdown context file for each subagent, along with a manifest. Maintainer tiaki’s README keeps shared preamble text and role-specific context in the same source. The generated preamble is byte-identical across files, giving prompts the same opening text for caching.</p>

<p lang="zh-CN"><code>sync-ctx diff</code> 按内容块展示改动，方便核对要发给某个角色的是哪一段。生成的文件可以交给现有流程分发，自动注入和排队发送更新则由文档中的可选 Paseo 插件提供。工具需要 Node.js 24 或更新版本。本文依据项目文档，未运行工具或插件。<a href="https://github.com/altiaki257-hue/sync-ctx">sync-ctx 项目仓库</a></p>

<p lang="en"><code>sync-ctx diff</code> shows changes by content block so you can see which passage to send to a role. You can distribute the generated files through your existing workflow. The README describes automatic injection and queued updates through the optional Paseo plugin. The tool requires Node.js 24 or later. This write-up is based on the project documentation, and we did not run the tool or plugin. <a href="https://github.com/altiaki257-hue/sync-ctx">sync-ctx repository</a></p>
