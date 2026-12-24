---
category: "coding"
summaryEn: "Poros combines job sources behind an MCP interface, deduplicates listings, and exposes which client integrations have real operator evidence."
summaryZh: "Poros 通过 MCP 合并多种职位来源并去重，同时公开哪些客户端连接已有运营者实证。"
tags: ["mcp", "job-search", "agents", "open-source"]
titleEn: "Poros Gives Job-Search Agents a Source-Linked Shortlist"
titleZh: "Poros 让求职代理生成带来源的职位候选清单"
blocks: [{"kind": "notice", "text": {"en": "Poros documents client status separately: ChatGPT and Gemini have reported OAuth activity, while several other search paths remain unverified.", "zh": "Poros 分开记录客户端状态：ChatGPT 和 Gemini 有 OAuth 活动报告，其他若干搜索路径仍未验证。"}, "title": {"en": "Client status", "zh": "客户端状态"}}, {"kind": "notice", "text": {"en": "The project warns that listings can be stale, incomplete, or conflicting, so results are candidates with evidence rather than guaranteed openings.", "zh": "项目提醒职位可能过期、不完整或互相冲突，因此结果是带证据的候选清单，而非保证有效的职位。"}, "title": {"en": "Data limitation", "zh": "数据限制"}}]
type: "insights"
version: "2026-12-24 project documentation"
verified: "2026-12-24"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-24T20:05:04+08:00"
sources: [{"title": "Show HN: Poros – Open-source job search engine for AI agents via MCP", "url": "https://poros-mcp.vercel.app/"}]
---
<p lang="zh-CN">Poros 把职位搜索接成一个 MCP 服务：它可以从 Firecrawl、Exa、SerpApi、职位 API 和 ATS 页面收集结果，合并重复职位，并给出带来源证据的排序。开发者可以通过 CLI、本地 stdio MCP 或自托管远程 MCP 使用同一套搜索接口，因而能把求职查询交给 ChatGPT、Claude 等客户端处理。</p>

<p lang="en">Poros turns job search into an MCP service. It can collect listings from Firecrawl, Exa, SerpApi, job APIs, and ATS pages, merge duplicates, and rank results while retaining source evidence. The same search core is available through a CLI, local stdio MCP, or a self-hosted remote MCP server, allowing clients such as ChatGPT or Claude to handle the query.</p>

<p lang="zh-CN">官方页面把“已验证”和“仅兼容”分开记录：运营者报告了 ChatGPT 的远程 MCP OAuth 连接和一次真实搜索，也报告了 Gemini 的 OAuth 刷新与认证请求；Claude 的 HTTP Bearer 配置、Grok 等路径则仍缺少完整的实时搜索证据。项目还明确提醒职位数据可能陈旧、缺失或冲突，所以更稳妥的用法是让代理生成带链接的候选列表，再回到原始招聘页面确认职位是否仍开放。</p>

<p lang="en">The project separates verified activity from compatibility claims. Its operator reported a production remote MCP OAuth connection and a real search for ChatGPT, plus an OAuth refresh and authenticated requests for Gemini. Claude’s HTTP Bearer setup and several Grok paths lack a recorded end-to-end live search. Poros also warns that listings may be stale, incomplete, or conflicting, so the safer workflow is to use the agent for an evidence-linked shortlist and then confirm each opening on the original hiring page.</p>
