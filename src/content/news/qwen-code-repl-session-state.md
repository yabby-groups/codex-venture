---
category: "coding"
summaryEn: "Qwen Code v0.29.5 lets successive JavaScript tool calls reuse a parsed JSON array. Save the cleaning logic or intermediate results to disk if you plan to resume the chat later."
summaryZh: "Qwen Code v0.29.5 允许多轮 JavaScript 工具调用复用同一份 JSON 数据。打算恢复聊天后继续分析，就先把清洗逻辑或中间结果存到文件里。"
tags: ["qwen-code", "javascript", "repl"]
titleEn: "Qwen Code’s REPL keeps your variables until you resume a saved chat"
titleZh: "Qwen Code 的 REPL 能跨轮复用变量，恢复聊天时会重新开始"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-07T22:00:46+08:00"
sources: [{"title": "Release v0.29.5", "url": "https://github.com/QwenLM/qwen-code/releases/tag/v0.29.5"}, {"title": "Targeted research", "url": "https://github.com/QwenLM/qwen-code/pull/18997"}]
---
<p lang="zh-CN">在 Qwen Code v0.29.5 的主会话里，把 Tool Mode 设为 REPL，就能读一次 JSON，再让后续工具调用用同一个变量做筛选和计数。DragonnZhang 在合并的改动中举了个例子：先把一个小型 JSON 数组存进变量，下一次调用再统计匹配的记录。REPL 在同一个活跃会话中复用 QuickJS 运行时，工具调用继续遵循当前审批规则。<a href="https://github.com/QwenLM/qwen-code/pull/18997">合并记录</a></p>

<p lang="en">In Qwen Code v0.29.5, select REPL in the main conversation’s Tool Mode setting to read a JSON file once and reuse the same variable for later filters and counts. In the merged change, DragonnZhang shows how to store a small JSON array in one call and count matching records in the next. REPL reuses one QuickJS runtime within the live session, with tool calls still subject to the active approval rules. <a href="https://github.com/QwenLM/qwen-code/pull/18997">Merged pull request</a></p>

<p lang="zh-CN">上下文压缩会保留运行时，并把一份有长度上限的变量名等标识符清单交给模型。恢复已保存的聊天则会启动新运行时，模型会在恢复后的第一次请求中收到旧变量已丢失的提示。子 Agent 每次调用都有独立的沙箱。要隔天接着查，先把清洗逻辑或中间结果存成文件。</p>

<p lang="en">Context compaction keeps the runtime alive and gives the model a bounded list of identifiers, including variable names. Resuming a saved chat starts a fresh runtime, and the model is told on its first new request that the old bindings are gone. Subagents get a fresh sandbox for each call. To pick up the analysis tomorrow, save the cleaning logic or intermediate results to a file.</p>
