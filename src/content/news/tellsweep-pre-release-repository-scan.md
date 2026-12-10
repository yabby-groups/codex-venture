---
category: "open-source"
summaryEn: "The repository linter flags placeholder copy, pasted chatbot replies, and other material that can slip through a successful build. Its P0 tier gives reviewers a place to start."
summaryZh: "构建成功后也值得查一遍占位文案和粘贴进去的聊天回复。tellsweep 把这类内容列为 P0，方便发版前优先核对。"
tags: ["tellsweep", "linting", "release-checks"]
titleEn: "tellsweep Checks for Placeholder Copy That Can Survive a Green Build"
titleZh: "构建通过后，tellsweep 还能查漏掉的占位文案"
type: "open-source"
version: "README snapshot verified 2026-12-10"
verified: "2026-12-11"
status: "current"
tested: false
project: "d37beedd293af2a20397c3f26543513b4f915f07b48503c0846918306e23994c"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-11T02:00:57+08:00"
sources: [{"title": "RunTimeAdmin/tellsweep", "url": "https://github.com/RunTimeAdmin/tellsweep"}]
---
<p lang="zh-CN">首页还留着占位文案，构建照样可能通过。RunTimeAdmin 的 MIT 开源工具 tellsweep 可以在发布前扫一遍项目。按项目文档，粘贴进去的聊天回复、模型省略的代码、密钥和占位文案都属于 P0，也就是作者建议发版前优先处理的发现。</p>

<p lang="en">A site can build successfully with placeholder copy still on the homepage. RunTimeAdmin’s MIT-licensed tellsweep adds a repository scan before release. Its documentation puts pasted chatbot replies, code omitted by a model, live keys, and placeholder copy in P0, the tier the author recommends addressing before shipping.</p>

<p lang="zh-CN">发布清单里可以把这项放在构建之后。先看 P0 命中的文件和上下文，确认确实需要修改，再按情况检查 P1 和 P2。扫描结果适合作为人工复查的起点。本文依据项目文档整理，未运行扫描。<a href="https://github.com/RunTimeAdmin/tellsweep">tellsweep 项目与用法</a></p>

<p lang="en">On a release checklist, put the scan after the build. Open the files flagged as P0 and check the surrounding context before deciding what to fix. Then review P1 and P2 as needed. Treat each finding as a lead for human review. This write-up is based on the project documentation. We did not run the scanner. <a href="https://github.com/RunTimeAdmin/tellsweep">tellsweep project and usage</a></p>
