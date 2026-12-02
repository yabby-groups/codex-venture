---
category: "agents"
summaryEn: "One Markdown file can hold project rules for Claude Code, Cursor, and Codex. The automatic step requires a paid API and sends it chat text after redaction."
summaryZh: "jevmem 从聊天中提取项目约定，写入 Claude Code、Cursor 和 Codex 共用的 Markdown 文件。采用前要确认哪些聊天内容可以交给付费 API 评分。"
tags: ["jevmem", "coding-agents", "project-memory"]
titleEn: "jevmem gives three coding assistants one rules file by sending chat text for scoring"
titleZh: "三个编码助手共用一份规则，jevmem 要把聊天文本发去评分"
type: "insights"
version: "Project README and MIT license, reviewed December 1, 2026"
verified: "2026-12-02"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-02T08:05:19+08:00"
sources: [{"title": "For Claude/ Cursor/ Codex, whenever we need to share a rule, this is how we do", "url": "https://github.com/Avinash-jetwani/jevmem"}]
---
<p lang="zh-CN">如果团队有人用 Cursor，有人用 Claude Code 或 Codex，同一条项目约定就可能散在三边的对话里。按 Avinash Jetwani 的项目 README，jevmem 会从聊天里提取项目决定、规则和试过但行不通的办法，写进仓库里的 <code>JEVMEM.md</code>，供三种助手读取。比如，团队可以把某条构建约定和此前失败的做法一起留在这个文件里。</p>

<p lang="en">When teammates use Cursor, Claude Code, and Codex, the same project rule can end up scattered across three sets of chats. Avinash Jetwani’s README describes how jevmem extracts decisions, rules, and failed approaches from those conversations and writes them to <code>JEVMEM.md</code> in the repository for all three assistants to read. That gives a team one place to record a build convention alongside the approach that already failed.</p>

<p lang="zh-CN">自动提取需要付费的 TypeSafe API 密钥。README 称，jevmem 会先移除常见密钥，再把消息文本发给 TypeSafe 评分，决定哪些内容值得留下。文档估算评分每千条消息约 0.19 美元，并注明随着文件变大，重新取回已保存条目的成本也会上升。对团队来说，要分别确认两件事：哪些约定适合进 Git，哪些对话文本可以在移除常见密钥后发给外部服务。</p>

<p lang="en">Automatic extraction requires a paid TypeSafe API key. The README says jevmem removes common secrets before sending message text to TypeSafe to score what’s worth keeping. It estimates about $0.19 per 1,000 messages for scoring and says retrieving saved entries costs more as the file grows. Teams have two decisions to make. Which rules belong in Git, and which conversations can go to an outside service after common secrets have been removed?</p>

<p lang="zh-CN">项目采用 MIT 许可证，可按项目选择启用。本篇依据 README 和许可证撰写，未运行集成或验证脱敏效果。<a href="https://github.com/Avinash-jetwani/jevmem">jevmem 仓库</a></p>

<p lang="en">The project uses the MIT license and is opt-in per project. This article draws on the README and license. We did not run the integrations or verify what the redaction catches. <a href="https://github.com/Avinash-jetwani/jevmem">jevmem repository</a></p>
