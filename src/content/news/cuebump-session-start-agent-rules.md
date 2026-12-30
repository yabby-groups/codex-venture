---
category: "coding"
summaryEn: "CueBump describes a session-start hook that loads shared rules and a skills catalog into agent memory, with token rotation as an operational tradeoff."
summaryZh: "CueBump 用会话启动钩子将共享规则和技能目录载入代理内存；令牌轮换和托管依赖是采用时需要考虑的取舍。"
tags: ["coding-agents", "agent-rules", "hooks"]
titleEn: "CueBump Loads Shared Agent Rules at Session Start"
titleZh: "CueBump 在会话启动时载入共享代理规则"
type: "insights"
version: "项目入门页，2026-12-30 核查"
verified: "2026-12-30"
status: "current"
tested: false
editorial: {"score": 66, "tier": "standard", "audience": "core"}
published: "2026-12-30T08:09:35+08:00"
sources: [{"title": "Show HN: CueBump – One Set of Agent Rules for Claude Code, Codex, and Cursor", "url": "https://cuebump.com/get-started.html"}]
---
<p lang="zh-CN">在多个仓库里维护编码代理规则时，CueBump 提供了一种集中更新的办法：把规则放在托管服务中，让会话启动钩子在下一次会话开始时取回完整规则和技能目录，注入会话内存。按项目入门页的说明，这些内容不会因此写入磁盘或提交到 Git。</p>

<p lang="en">CueBump offers a way to update coding-agent rules across repositories from one place: store the guidance in its hosted service, then use a session-start hook to fetch the full rules and a skills catalog into the next session’s memory. According to the project’s getting-started page, that content is not written to disk or committed to Git by the hook.</p>

<p lang="zh-CN">这个设计把跨仓库同步交给了服务和令牌。入门页称，读取令牌可供钩子获取内容；令牌只显示一次，轮换后旧令牌立即失效，使用它的代理和钩子必须更新。团队因此需要决定，下一次会话自动获得新规则的便利，是否值得承担托管依赖和令牌管理成本。以上基于<a href="https://cuebump.com/get-started.html">项目文档</a>，尚未经实际运行验证。</p>

<p lang="en">The tradeoff is a dependency on the service and its tokens. The getting-started page says hooks can use a reader token to retrieve content; tokens are shown only once, and rotation immediately invalidates the old token, so agents and hooks using it must be updated. Teams can weigh the convenience of refreshed guidance in the next session against hosting and token-management overhead. This account is based on the <a href="https://cuebump.com/get-started.html">project documentation</a>; the workflow has not been tested by the editors.</p>
