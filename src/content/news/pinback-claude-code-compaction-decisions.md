---
category: "coding"
summaryEn: "PinBack documents a way to restore explicitly pinned project constraints after Claude Code compacts a session, with a receipt for reviewing what the summary retained."
summaryZh: "PinBack 尝试在 Claude Code 压缩会话后送回手动固定的项目约束，并留下可供回看的摘要对照记录。"
tags: ["claude-code", "coding-agents", "context-management"]
titleEn: "PinBack brings pinned decisions back after Claude Code compacts"
titleZh: "会话压缩后，PinBack 把固定的项目约束送回 Claude Code"
type: "insights"
version: "README reviewed 2026-12-19"
verified: "2026-12-19"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-19T20:04:43+08:00"
sources: [{"title": "PinBack Re-inject pinned decisions after Claude Code compacts", "url": "https://github.com/VW602/pinback"}]
---
<p lang="zh-CN">Claude Code 压缩长会话时，早先说过的项目约束可能没有进入摘要。PinBack 的项目 README 提出了一种补救办法：把开发者明确固定的决策写入 <code>.pinback/decisions.md</code>，再通过 Claude Code hooks 在压缩后重新注入。例如，可以固定“不要改动数据库迁移目录”这样的规则。</p>

<p lang="en">When Claude Code compacts a long session, an earlier project constraint may be left out of the summary. PinBack’s README describes a way to restore it: explicitly pinned decisions are saved in <code>.pinback/decisions.md</code> and re-injected after compaction through Claude Code hooks. A developer could pin a rule such as “do not modify the database migrations directory.”</p>

<p lang="zh-CN">README 称，工具还会生成一份记录，显示哪些固定决策出现在压缩摘要中、哪些被遗漏，方便开发者回看。它在本地运行，需要 Node.js 18 或更高版本，不需要 API 密钥或调用大模型；项目采用 MIT 许可。这些功能来自<a href="https://github.com/VW602/pinback">项目文档</a>，本站尚未运行验证，重新注入也不能保证模型遵守约束。</p>

<p lang="en">The README says the tool also writes a receipt showing which pinned decisions appeared in the compacted summary and which were dropped, giving developers something to review. It runs locally on Node.js 18 or later, needs no API keys or LLM calls, and is MIT licensed. These capabilities come from the <a href="https://github.com/VW602/pinback">project documentation</a>; we have not run the tool, and re-injection cannot guarantee that the model will follow a constraint.</p>
