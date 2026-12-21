---
category: "coding"
summaryEn: "On a 16 GB M1 Pro, bonsai-mac’s author reports that inference engine changes made a local coding agent faster, while a reference task still took roughly 90 minutes."
summaryZh: "在 16GB M1 Pro 上，bonsai-mac 作者报告推理引擎调整加快了本地编码代理，但一个参考任务仍需约 90 分钟。"
tags: ["local-ai", "coding-agents", "mac"]
titleEn: "A 16 GB Mac coding agent got faster when its author measured the engine"
titleZh: "让 16GB Mac 上的编码代理提速，作者先测了推理引擎"
type: "stories"
version: "作者于 2026-12-20 公开的 16GB M1 Pro 运行记录"
verified: "2026-12-22"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-22T00:08:56+08:00"
sources: [{"title": "Show HN: Bonsai-Mac – local coding agent on 16+GB Macs for long running tasks", "url": "https://github.com/tchekov/bonsai-mac"}]
---
<p lang="zh-CN">为了让一台 16GB M1 Pro Mac 执行本地编码任务，开发者 tchekov 花了几周调整任务系统，后来发现更大的速度变化来自推理引擎。作者报告，将 KV 缓存改为 f16 后，实际代理工作速度从约每秒 5 token 升至 8 token；换用 PrismML 的 llama.cpp 分支后升至约 13 token。</p>

<p lang="en">While trying to run a local coding agent on a 16 GB M1 Pro Mac, developer tchekov spent weeks tuning the task system before finding larger speed gains in the inference engine. The author reports that switching the KV cache to f16 raised useful agent throughput from about 5 to 8 tokens per second; using PrismML’s llama.cpp fork brought it to roughly 13.</p>

<p lang="zh-CN">作者用的参考任务是在一个小型 C 库中加入 JSON Pointer：首次完成花了近 14 小时，后来同一任务用 Bonsai 模型约需一个半小时。这个结果来自作者的单机记录，不能当作其他任务或 16GB Mac 的通用基准；记录也不足以把全部耗时改善归因于引擎改动。不过，它给愿意用时间换本地运行的开发者一个具体检查顺序：先记录生成速度和任务完成时间，再决定是否继续调整任务循环。</p>

<p lang="en">The reference job was to add JSON Pointer support to a small C library. The first completed run took nearly 14 hours; later, the same job took about an hour and a half with the Bonsai model, according to the author. This is a single-machine account, not a general benchmark for other tasks or 16 GB Macs, and the record does not attribute the entire reduction to engine changes. For developers willing to trade time for local execution, it suggests recording generation speed and completion time before investing further in the task loop.</p>

<p lang="zh-CN">项目 <a href="https://github.com/tchekov/bonsai-mac">bonsai-mac</a> 的 README 还提醒，代理可以不经询问修改电脑上的文件；代码和文档几乎都由 AI 编码代理编写，作者虽做了引导和测试，但没有逐行审查。让它无人值守运行前，这些都是需要纳入决定的条件。</p>

<p lang="en">The <a href="https://github.com/tchekov/bonsai-mac">bonsai-mac</a> README also warns that the agent can change files without asking. AI coding agents wrote almost all of the code and documentation; the author guided and tested them but did not review every line. Those conditions matter when deciding whether to leave it running unattended.</p>
