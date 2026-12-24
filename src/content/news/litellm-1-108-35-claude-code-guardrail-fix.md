---
category: "open-source"
summaryEn: "LiteLLM 1.108.35 fixes a Claude Code guardrail regression and documents a PgBouncer password requirement for a specific sidecar deployment."
summaryZh: "LiteLLM 1.108.35 修复 Claude Code 的 guardrail 400 回归，并提醒特定 sidecar 部署必须为 PgBouncer 配置数据库密码。"
tags: ["litellm", "claude-code", "guardrails", "pgbouncer"]
titleEn: "LiteLLM 1.108.35 fixes Claude Code guardrails and adds an upgrade check"
titleZh: "LiteLLM 1.108.35 修复 Claude Code guardrail，并增加升级检查"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-24T10:00:26+08:00"
sources: [{"title": "1.108.35 (LTS)", "url": "https://github.com/BerriAI/litellm/releases/tag/v1.108.35"}]
---
<h2><span lang="zh-CN">LiteLLM 1.108.35 修复 Claude Code 的 guardrail 400，但升级前先检查数据库密码</span><span lang="en">LiteLLM 1.108.35 fixes Claude Code guardrail 400s, but check the database password before upgrading</span></h2>

<p lang="zh-CN">LiteLLM 1.108.35 LTS 修复了一个回归：Claude Code 请求 <code>/v1/messages</code> 时，guardrail 会因 billing header 返回 400。此前版本 1.108.34 引入了这个问题，因此正在通过 LiteLLM 网关运行 Claude Code 且启用 guardrail 的团队，应先确认错误是否符合这一范围。</p>

<p lang="en">LiteLLM 1.108.35 LTS fixes a regression in which guardrails returned 400 for Claude Code requests to <code>/v1/messages</code> because of the billing header. The regression began in 1.108.34, so teams routing Claude Code through LiteLLM with guardrails should first check whether their failures match this scope.</p>

<p lang="zh-CN">本版本还有一个部署前置条件：如果启用了 spend-log collector sidecar 和内置 PgBouncer，<code>DATABASE_URL</code> 必须包含密码。PgBouncer 1.26.2 现在拒绝空密码；未启用这项组合功能的默认部署不受该变更影响。升级时应把网关版本验证和连接串检查放在同一项变更中。</p>

<p lang="en">There is also a deployment prerequisite: installations using the spend-log collector sidecar with built-in PgBouncer must have a password in <code>DATABASE_URL</code>. PgBouncer 1.26.2 now rejects empty passwords; default deployments without this feature combination are unaffected. Treat the version check and connection-string check as one upgrade task.</p>
