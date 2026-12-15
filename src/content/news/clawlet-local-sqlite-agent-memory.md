---
category: "agents"
summaryEn: "Clawlet bundles SQLite and vector search into a personal assistant, while leaving the model provider to be configured separately."
summaryZh: "Clawlet 将 SQLite 和向量搜索打包进个人助手；记忆索引可保存在本地，模型提供商仍需单独配置。"
tags: ["ai-agents", "sqlite", "memory"]
titleEn: "Clawlet keeps an assistant's memory index in local SQLite"
titleZh: "Clawlet 把个人助手的记忆索引放进本地 SQLite"
type: "insights"
version: "README，2026-12-15 核查"
verified: "2026-12-15"
status: "current"
tested: false
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-15T08:10:21+08:00"
sources: [{"title": "Show HN: Clawlet – AI agent with built-in semantic memory, one binary", "url": "https://github.com/mosaxiv/clawlet"}]
---
<p lang="zh-CN">Clawlet 把个人助手的记忆搜索放进内置的 SQLite 和 sqlite-vec，而不是要求用户另行部署向量数据库。项目 README 将它描述为无需额外运行时的静态二进制，并称其支持混合语义记忆搜索。</p>

<p lang="en">Clawlet puts memory search for a personal assistant in bundled SQLite and sqlite-vec, avoiding a separate vector database deployment. Its README describes a static binary that needs no separate runtime and supports hybrid semantic memory search.</p>

<p lang="zh-CN">作者的项目介绍称，索引保存在本地 SQLite 文件中，搜索结合向量相似度和全文检索。模型提供商仍需单独配置，因此本地保存索引本身不意味着模型也在本地运行。项目提供 <a href="https://github.com/mosaxiv/clawlet">GitHub 入口</a>，采用 MIT 许可证；本文基于项目资料，未运行验证记忆质量或资源占用。</p>

<p lang="en">The author's project description says the index is stored in a local SQLite file and combines vector similarity with full-text search. A model provider still needs separate configuration, so a local index does not by itself mean the model runs locally. The <a href="https://github.com/mosaxiv/clawlet">project is on GitHub</a> under the MIT license. This account is based on project materials; we have not tested memory quality or resource use.</p>
