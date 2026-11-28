---
category: "agents"
summaryEn: "A preprint finds that model-written conversation summaries can influence an experimental authorizer. For agents with external side effects, review whether approvals still have a verifiable source after compaction."
summaryZh: "预印本报告，模型生成的会话摘要会影响实验性授权器的判断。对能操作外部系统的 Agent，评审时可检查压缩后能否继续追溯用户确认。"
tags: ["agents", "authorization", "context-compaction"]
titleEn: "After an agent compacts a chat, can it still verify who approved an action?"
titleZh: "Agent 压缩会话后，还能核对是谁批准了操作吗？"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-29T04:45:46+08:00"
sources: [{"title": "LLM Agent Authorization Across Context Compaction", "url": "https://arxiv.org/abs/2611.32194"}]
---
<p lang="zh-CN">一篇关于 Agent 授权的预印本报告，作者在观察到的 Claude Code 和 Codex 自动上下文压缩中，看到模型生成的摘要以用户消息的角色进入后续会话。在他们用 Progent 进行的实验里，授权器根据当前请求推导权限时，摘要中的内容会影响它允许的操作。观察范围限于论文记录的压缩行为，授权结果来自论文的实验配置。</p>

<p lang="en">A preprint on agent authorization reports that, in the automatic context compactions the authors observed in Claude Code and Codex, model-written summaries entered the continuing conversation under the user role. In their Progent experiment, what the summary contained affected which actions the authorizer allowed when it derived permissions from the current request. The observations cover the compactions studied, and the authorization results come from the paper’s experimental setup.</p>

<p lang="zh-CN">评审能写入外部系统的长会话 Agent 时，可以检查执行端能否在压缩后继续核对一份独立的用户确认记录。这份记录应绑定获批动作及其关键参数，让执行端有依据判断下一步是否仍在授权范围内。<a href="https://arxiv.org/abs/2611.32194">论文预印本</a></p>

<p lang="en">When reviewing a long-running agent that can write to external systems, check whether its execution layer can still verify a separate record of user approval after compaction. Binding that record to the approved action and its key parameters gives the execution layer a way to check whether the next action is covered. <a href="https://arxiv.org/abs/2611.32194">Preprint</a></p>
