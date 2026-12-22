---
category: "open-source"
summaryEn: "The project says its local scanner can flag repeated reads and loops across coding-agent sessions, giving developers leads to inspect alongside estimated token costs."
summaryZh: "项目称，本地扫描可以标记编码 Agent 会话中的重复读取和循环，帮助开发者结合 token 费用估算回看可疑会话。"
tags: ["coding-agents", "local-tools", "rust"]
titleEn: "Thinkxray flags repeated file reads in coding-agent sessions"
titleZh: "Thinkxray 帮你找出编码 Agent 反复读取的文件"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-22T20:00:18+08:00"
sources: [{"title": "sagox/thinkxray", "url": "https://github.com/sagox/thinkxray"}]
---
<p lang="zh-CN">编码 Agent 反复读取同一个文件时，<a href="https://github.com/sagox/thinkxray">thinkxray</a> 试图帮开发者找到值得回看的会话。项目 README 称，运行一次本地扫描即可发现 Claude Code、Codex CLI 和 Gemini 的会话记录，并标记两次读取之间没有编辑的重复文件读取，以及推理或工具循环。</p>

<p lang="en">When a coding agent reads the same file repeatedly, <a href="https://github.com/sagox/thinkxray">thinkxray</a> aims to help developers find sessions worth reviewing. Its README says one local scan can discover Claude Code, Codex CLI, and Gemini session records and flag repeated file reads with no intervening edit, as well as reasoning or tool loops.</p>

<p lang="zh-CN">扫描还会给出 token 用量和费用估算；估算不是实际账单，重复读取或循环也只是排查线索，是否必要仍要结合会话判断。项目作者将它描述为离线 Rust 命令行工具，采用 MIT 许可；以上功能来自项目文档，未经本站运行验证。</p>

<p lang="en">The scan also reports token usage and estimated costs. An estimate is not an actual bill, and repeated reads or loops are leads to investigate: their usefulness depends on the session. The author describes the project as an offline Rust command-line tool; it is MIT licensed. These capabilities come from the project documentation and have not been tested by this publication.</p>
