---
category: "coding"
summaryEn: "A MemoWagon author’s comparison shows how a retrieval trigger can add historical context even when the relevant records are already in the prompt."
summaryZh: "MemoWagon 作者的一次对照显示，规则已经贴进提示词时，检索触发器仍可能重复加入历史上下文。"
tags: ["coding-agents", "context", "retrieval"]
titleEn: "When agent memory retrieves records already in the prompt"
titleZh: "规则已经写进提示词，代理记忆还在重复检索"
type: "workflows"
version: "Author-reported comparison; version unspecified"
verified: "2026-12-30"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-30T00:00:47+08:00"
sources: [{"title": "My tool used 41.6% more tokens than Claude Code. Then it used 37.8% fewer.", "url": "https://dev.to/bruce601080102/my-tool-used-416-more-tokens-than-claude-code-then-it-used-378-fewer-5fi"}]
---
<p lang="zh-CN">Bruce Tsai 把 706 条决策记录放进提示词后，自己的工具仍触发了历史记录检索。在他报告的<a href="https://dev.to/bruce601080102/my-tool-used-416-more-tokens-than-claude-code-then-it-used-378-fewer-5fi">一次对照</a>中，使用该工具比直接运行 Claude Code 多消耗了 41.6% 的 token。触发逻辑识别了提示词中的“records”，却没有理解所需规则已在后文提供。</p>

<p lang="en">After Bruce Tsai put 706 decision records in a prompt, his tool still triggered a search through historical records. In <a href="https://dev.to/bruce601080102/my-tool-used-416-more-tokens-than-claude-code-then-it-used-378-fewer-5fi">one comparison he reports</a>, the tool used 41.6% more tokens than running Claude Code directly. Its trigger recognized the word “records” but missed that the required rules followed in the prompt.</p>

<p lang="zh-CN">Tsai 开发 MemoWagon 是为了在 Claude Code 和 Codex 之间切换时查找本地决策及其来源。维护代理记忆时，可以用已经包含完整规则的提示词运行任务，查看检索触发记录和实际注入的内容，记下哪些内容与提示词重复，以及该次运行的 token 用量。再与同一任务不注入历史记录的运行比较，并记录两次条件；比较结果只适用于所测任务。</p>

<p lang="en">Tsai built MemoWagon to find local decisions and their conversation sources when switching between Claude Code and Codex. To check an agent memory setup, run a task with the complete rules already in the prompt, inspect the retrieval trigger and the content actually injected, and record any duplication and the run’s token usage. Compare it with a run of the same task without injected history, recording the conditions of both runs. The result applies only to the task tested.</p>

<p lang="zh-CN">上述 41.6% 是作者报告的一次对照，不代表所有任务的成本变化。检查触发条件和注入内容可以帮助决定什么时候需要历史记录，但这份材料没有提供可推广的节省幅度。</p>

<p lang="en">The 41.6% figure comes from one comparison reported by the author and does not establish the cost impact across tasks. Inspecting triggers and injected content can help decide when historical records are needed; the supplied account does not establish a general savings rate.</p>
