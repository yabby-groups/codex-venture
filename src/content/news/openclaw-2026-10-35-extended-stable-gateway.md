---
category: "agents"
summaryEn: "OpenClaw 2026.10.35 brings fixes for Gateway update checks, queued Codex follow-ups, and Slack thread replies to npm and Docker deployments on the extended-stable branch."
summaryZh: "OpenClaw 2026.10.35 为通过 npm 或 Docker 部署的长期维护分支修复了 Gateway 更新验证、排队的 Codex 追问和 Slack 线程回复问题。"
tags: ["openclaw", "gateway", "extended-stable", "self-hosting"]
titleEn: "OpenClaw’s October Gateway branch gets a December patch"
titleZh: "OpenClaw 在 12 月为 10 月 Gateway 分支发布补丁"
editorial: {"score": 62, "tier": "standard", "audience": "core"}
published: "2026-12-06T10:00:31+08:00"
sources: [{"title": "openclaw 2026.10.35", "url": "https://github.com/openclaw/openclaw/releases/tag/v2026.10.35"}]
---
<p lang="zh-CN">还在用 OpenClaw 2026.10.34 自托管 Gateway，可以沿 10 月分支拿到更新和聊天修复。OpenClaw 于 12 月 6 日发布 2026.10.35，覆盖核心 npm 包、Gateway Docker 镜像和官方 npm 插件。项目把这个 extended-stable 分支作为当前的长期支持（LTS）对应渠道。</p>

<p lang="en">If you self-host OpenClaw Gateway on 2026.10.34, you can pick up fixes for upgrades and chat while staying on the October branch. OpenClaw released 2026.10.35 on December 6 for the core npm package, Gateway Docker images, and official npm plugins. The project treats this extended-stable branch as its current equivalent of long-term support (LTS).</p>

<p lang="zh-CN">发布说明列出的修复包括让 Doctor 检查工具在更新期间避免重启 Gateway，并让运行正常的 Gateway 在协议变化后或使用 Tailscale Serve、Funnel 时通过验证。公告将这组更新修复归功于 @steipete。聊天方面，排队的 Codex 追问会继续走订阅路由，Slack 线程中的普通回复也能送达正在处理的对话轮次。</p>

<p lang="en">According to the release notes, fixes credited to @steipete keep the Doctor utility from restarting the Gateway mid-update and let healthy gateways pass verification after a protocol change or when using Tailscale Serve or Funnel. Queued Codex follow-ups now stay on the subscription route, and ordinary Slack thread replies can reach a turn already in progress.</p>

<p lang="zh-CN">官方公告将 2026.10.35 的发布范围限定在 Gateway 一侧。原生应用的更新要单独查发布记录。公告也标明，补丁发布时项目的最新版是 2026.12.3。<a href="https://github.com/openclaw/openclaw/releases/tag/v2026.10.35">官方发布说明</a></p>

<p lang="en">The official notes list 2026.10.35 as a Gateway-side release. Check the release history separately for native app updates. The notes also identify 2026.12.3 as the latest OpenClaw version at the time. <a href="https://github.com/openclaw/openclaw/releases/tag/v2026.10.35">Official release notes</a></p>
