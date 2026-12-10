---
category: "coding"
summaryEn: "When an agent overlooks a stored convention, inspect the MCP calls and results to see whether it skipped the lookup, missed the record, or retrieved it without applying it."
summaryZh: "Agent 没用上已存的项目约定时，查看 MCP 工具调用和返回结果，可以区分没查、查了没找到、找到了却没用三种情况。"
tags: ["mcp", "agent-memory", "developer-tools"]
titleEn: "Your agent forgot a project rule after you switched editors. Did it look it up?"
titleZh: "换了编辑器，Agent 怎么没想起项目约定？"
type: "workflows"
version: "halflife-mcp design described on 2026-12-09"
verified: "2026-12-10"
status: "current"
tested: false
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-12-10T08:00:37+08:00"
sources: [{"title": "My Agent's Memory Server Can't See the Conversation. That's the Point.", "url": "https://dev.to/oleg67/my-agents-memory-server-cant-see-the-conversation-thats-the-point-25fg"}]
---
<p lang="zh-CN">换了编辑器，项目记忆还能查，但新客户端里的 Agent 可能一次都没查过。Oleh Yudin 在介绍 halflife-mcp 时解释了这个差别。原先的 Claude Code hooks 由客户端在指定的会话事件发生时触发，可以自动记录和召回。改成通过模型上下文协议（MCP）提供工具后，服务端只收到模型发出的记忆操作，看不到其余对话。Markdown 保存原始记录，SQLite 搜索索引可从这些记录重建。</p>

<p lang="en">Switch editors and your project memory can still be searchable, even if the agent in the new client has never queried it. Oleh Yudin explains how that happens in his write-up of halflife-mcp. His earlier Claude Code hooks ran at specific session events, which let them capture and retrieve memories automatically. After the move to the Model Context Protocol (MCP), the server receives the memory operations the model requests and has no view of the rest of the conversation. Markdown holds the source records, and the SQLite search index can be rebuilt from them.</p>

<p lang="zh-CN">如果需要在固定客户端自动记录会话事件，先看它提供哪些 hooks。如果要在多个客户端查同一份记录，选一个能显示本次会话的 MCP 工具调用及返回结果的环境，确认目标客户端已向模型开放记忆工具。选一条已存的项目约定，给 Agent 一个能从输出判断它是否遵守该约定的任务，提示里先别把约定告诉它。</p>

<p lang="en">If you need automatic capture at session events in a single client, start with the hooks it offers. If you want several clients to search the same records, use an environment that shows MCP tool calls and their results for the session. Confirm that the target client exposes the memory tool to the model. Pick a stored project convention and give the agent a task whose output will show whether it followed the convention. Leave the convention out of the prompt.</p>

<p lang="zh-CN">如果完整记录里没有读取调用，先检查模型是否收到了何时召回记忆的指引。如果发出了读取请求，工具也正常返回，但结果里没有那条约定，就核对查询用词、目标记录和索引。如果工具返回了约定，而 Agent 的输出仍未遵守它，问题就出在读取之后，单看这次记录无法确定原因。如果环境不显示调用或返回结果，就无法用这套方法区分三种情况。这个检查流程依据作者公开描述的设计，具体表现要在目标客户端里观察。<a href="https://dev.to/oleg67/my-agents-memory-server-cant-see-the-conversation-thats-the-point-25fg">Yudin 的设计记录</a></p>

<p lang="en">If the complete trace contains no retrieval call, check whether the model received guidance on when to recall memories. If the tool ran successfully but its result omitted the convention, check the query wording and which records and index it searched. If the tool returned the convention and the agent still failed to follow it, the failure occurred after retrieval. The trace alone cannot explain why. If the environment hides calls or results, this check cannot distinguish the three outcomes. The workflow follows the author’s published design. Check the behavior in the target client. <a href="https://dev.to/oleg67/my-agents-memory-server-cant-see-the-conversation-thats-the-point-25fg">Yudin’s design write-up</a></p>
