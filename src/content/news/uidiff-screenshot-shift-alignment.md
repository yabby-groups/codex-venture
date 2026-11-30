---
category: "open-source"
summaryEn: "Pamin Labs’ screenshot CLI reports how far content moved and marks local changes, helping reviewers see what an AI-edited page actually changed."
summaryZh: "Pamin Labs 的截图比较工具会报告内容移动了多远，同时框出局部编辑，方便审查 AI 改过的页面。"
tags: ["visual-review", "frontend", "cli"]
titleEn: "uidiff aligns shifted content before marking screenshot edits"
titleZh: "uidiff 先对齐被推移的内容，再框出截图改动"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-11-30T11:03:48+08:00"
sources: [{"title": "pamin-labs/uidiff", "url": "https://github.com/pamin-labs/uidiff"}]
---
<p lang="zh-CN">编码 Agent 在页面里插入一行，下面的内容跟着下移，逐像素比较就可能标出一大片差异。Pamin Labs 的 uidiff 会先对齐一起移动的内容，报告位移量，再用方框区分新增、删除和修改。项目 README 用一对聊天界面截图演示了三处变化：删掉一条消息、插入一条消息，还有一个气泡的颜色略微变浅。</p>

<p lang="en">When a coding agent inserts a row, the content below it shifts, and a pixel diff can highlight much of the page. Pamin Labs’ uidiff aligns content that moved together, reports the offset, and boxes insertions, removals, and edits separately. The project README illustrates this with two chat screenshots showing a removed message, an inserted message, and a slightly lighter bubble.</p>

<p lang="zh-CN">这个采用 MIT 许可证的命令行工具接受 PNG、JPEG 或 WebP 截图，输出标注图和 JSON。审查 AI 改过的页面时，可以把标注图附到 PR，让审查者在同一张图里看到局部修改和整段位移。比较范围由输入的那两张截图决定。本文依据项目文档，编辑部未运行。<a href="https://github.com/pamin-labs/uidiff">uidiff 项目仓库</a></p>

<p lang="en">The MIT-licensed CLI accepts PNG, JPEG, or WebP screenshots and produces an annotated image and JSON. On a PR for an AI-edited page, the annotated image can show reviewers local edits and larger shifts together. The comparison covers what appears in the two input screenshots. This account is based on the project documentation. We did not run the tool. <a href="https://github.com/pamin-labs/uidiff">uidiff repository</a></p>
