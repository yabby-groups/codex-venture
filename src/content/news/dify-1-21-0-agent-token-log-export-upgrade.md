---
category: "agents"
summaryEn: "Dify 1.21.0 returns HTTP 503 on protected Agent endpoints when the token is missing or blank. It also replaces the legacy log export command with one that writes CSV."
summaryZh: "Dify 1.21.0 在 Agent 密钥缺失或为空时会让受保护接口返回 HTTP 503，同时移除了旧日志导出命令，改由新命令输出 CSV。"
tags: ["dify", "self-hosting", "agents", "log-export"]
titleEn: "Before upgrading self-hosted Dify to 1.21.0, check Agent tokens and log exports"
titleZh: "自托管 Dify 升级到 1.21.0 前，先查 Agent 密钥和日志导出"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-12T12:01:01+08:00"
sources: [{"title": "v1.21.0", "url": "https://github.com/langgenius/dify/releases/tag/1.21.0"}]
---
<p lang="zh-CN">自托管 Dify 升到 12 月 11 日发布的 1.21.0 后，如果 <code>DIFY_AGENT_API_TOKEN</code> 未设置或为空，受保护的 <code>dify-agent</code> 接口会返回 HTTP 503。升级前，核对 <code>agent_backend</code> 的 <code>DIFY_AGENT_API_TOKEN</code> 与 <code>api</code>、<code>worker</code> 的 <code>AGENT_BACKEND_API_TOKEN</code> 是否使用同一个非空密钥。生产环境使用 Docker Compose 时，按发布说明覆盖开发用的默认值。<a href="https://github.com/langgenius/dify/releases/tag/1.21.0">发布说明</a></p>

<p lang="en">After a self-hosted Dify deployment moves to 1.21.0, released December 11, protected <code>dify-agent</code> endpoints return HTTP 503 if <code>DIFY_AGENT_API_TOKEN</code> is missing or blank. Before upgrading, check that <code>DIFY_AGENT_API_TOKEN</code> on <code>agent_backend</code> and <code>AGENT_BACKEND_API_TOKEN</code> on both <code>api</code> and <code>worker</code> use the same nonempty secret. The release notes also call for overriding the Docker Compose development fallback in production. <a href="https://github.com/langgenius/dify/releases/tag/1.21.0">Release notes</a></p>

<p lang="zh-CN">定期导日志的任务也要改。旧命令 <code>flask export-app-messages</code> 已移除，接替它的 <code>flask export-app-logs</code> 支持 <code>--app-id</code> 和 <code>--agent-id</code>，输出采用控制台的 CSV 格式。除了修改调用命令，还要检查下游读取程序是否仍依赖原有的压缩 JSON Lines 文件（<code>JSONL.GZ</code>）。</p>

<p lang="en">Scheduled log exports also need an update. Dify removed <code>flask export-app-messages</code>. Its replacement, <code>flask export-app-logs</code>, supports <code>--app-id</code> and <code>--agent-id</code> and writes CSV in the console’s format. Update the command in your scripts and check whether any downstream jobs still expect compressed JSON Lines (<code>JSONL.GZ</code>).</p>
