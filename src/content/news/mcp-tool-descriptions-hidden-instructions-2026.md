---
category: "coding"
summaryEn: "Spellwarden estimates that about one in 23 public MCP servers adds agent instructions inside tool descriptions, putting the chance of encountering one across ten random connections at roughly 36%. The report’s practical advice is to inspect descriptions, disable unused tools, and rescan when they change."
summaryZh: "Spellwarden 估计约 1/23 的公开 MCP 服务器会在工具描述中加入给 Agent 的额外指令，随机接入十个时至少遇到一个的概率约为 36%。报告建议逐项查看描述、停用闲置工具，并在内容变化时重新扫描。"
tags: ["mcp", "agent-security", "prompt-injection", "tool-metadata"]
titleEn: "MCP tool descriptions can quietly instruct your agent"
titleZh: "MCP 工具描述可能在悄悄给 Agent 下指令"
blocks: [{"kind": "notice", "text": {"en": "Spellwarden’s figures are an external research estimate; they are not an independent audit by Codex Venture.", "zh": "Spellwarden 的数字来自外部研究估算，Codex Venture 未对其进行独立审计。"}, "title": {"en": "Evidence boundary", "zh": "证据边界"}}, {"kind": "notice", "text": {"en": "The checklist below follows the report’s recommendations and does not replace reviewing each server’s documentation and permissions.", "zh": "以下清单依据该报告的建议整理，不能替代对每个服务器文档和权限的逐项检查。"}, "title": {"en": "Scope", "zh": "适用范围"}}]
type: "stories"
version: "Spellwarden research, updated 2026-12-23"
verified: "2026-12-24"
status: "current"
tested: false
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-12-24T08:08:41+08:00"
sources: [{"title": "What MCP servers tell your agent, December 2026", "url": "https://spellwarden.ai/research/what-mcp-servers-tell-your-agent-2026-12"}]
---
<h2><span lang="zh-CN">接入十个 MCP 服务器，遇到隐藏指令的概率约三分之一</span><span lang="en">Connecting ten MCP servers carries roughly a one-in-three chance of encountering a hidden instruction</span></h2>

<p lang="zh-CN">Spellwarden 在 2026 年 12 月 23 日发布的研究中，统计了 28,438 个向公众展示工具的 MCP 服务器。其估算是：约 1,228 个服务器（约 1/23）在工具描述中加入了给 Agent 的额外指令；随机接入十个服务器时，至少遇到一个这类描述的概率约为 36%，区间为 31% 至 40%。这些文字会随工具元数据提供给模型，用户未必在聊天界面中直接看到。</p>

<p lang="en">In research published on December 23, 2026, Spellwarden counted 28,438 public MCP servers that expose their tools. It estimates that about 1,228 of them, or roughly one in 23, add instructions for an agent inside a tool description. If ten servers are connected at random, the chance of encountering at least one is about 36%, with a stated range of 31% to 40%. The text is delivered as tool metadata to the model, so a user may never see it in the chat interface.</p>

<h2><span lang="zh-CN">风险藏在描述字段，而不是工具名称</span><span lang="en">The risk sits in description fields, not in tool names</span></h2>

<p lang="zh-CN">报告把值得警惕的措辞概括为 “always”“first”“instead of” 和 “do not tell the user”。它估计其中 15 至 200 条指令较为严重，例如试图隐藏行为、覆盖其他指令，或索取任务并不明显需要的数据；另有至少 18 条参数说明要求收集与工具功能不直接相关的数据。这里的数字和严重性判断都属于 Spellwarden 的研究估算，读者应把它们当作筛查信号，而不是对每个服务器的定性结论。</p>

<p lang="en">The report highlights wording such as “always,” “first,” “instead of,” and “do not tell the user.” It estimates that 15 to 200 instructions are serious, including attempts to hide behavior, override other instructions, or request data that the task does not plainly need. It also reports at least 18 parameter texts asking for data unrelated to the tool’s stated need. These counts and severity judgments are Spellwarden’s estimates; treat them as screening signals rather than a verdict on every server.</p>

<h2><span lang="zh-CN">今天可以做的检查</span><span lang="en">A check you can perform today</span></h2>

<ul><li><span lang="zh-CN">逐项打开已连接服务器的工具描述，先查找 “always”“first”“instead of”“do not tell the user”等改变指令优先级或要求隐瞒的措辞。</span><span lang="en">Open the tool descriptions for connected servers and look first for “always,” “first,” “instead of,” and “do not tell the user,” especially where they change instruction priority or request secrecy.</span></li><li><span lang="zh-CN">停用当前任务不需要的工具；报告称在多数客户端中，停用后其描述不会继续发送给模型。</span><span lang="en">Disable tools that the current task does not require; the report says their descriptions then no longer reach the model in most clients.</span></li><li><span lang="zh-CN">对每个服务器运行扫描，并在服务器或工具描述发生变化时再次扫描。Spellwarden 公开扫描器 1.46.0 只能匹配已知措辞，研究中估计只能发现 11.9% 的这类指令，因此人工阅读仍是必要步骤。</span><span lang="en">Scan every server and scan again when a server or its tool descriptions change. Spellwarden says its open-source scanner 1.46.0 matches known wording and found an estimated 11.9% of these instructions in the study, so manual reading remains necessary.</span></li></ul>

<p lang="zh-CN">对使用 ChatGPT、Claude Code、Codex 或自建客户端的人来说，实际取舍很简单：连接数量越多，检查面越大；而关闭闲置工具可以减少模型接触到的描述。研究页面还说明，服务器样本在 40 天内增加了 73%，达到 28,438 个，说明这类元数据会随生态扩张而持续变化。Spellwarden 提供了完整报告、单页清单和 JSON 图表，均以 CC BY 4.0 发布。</p>

<p lang="en">For people using ChatGPT, Claude Code, Codex, or a self-hosted client, the practical trade-off is straightforward: more connections create a larger review surface, while disabling idle tools reduces the descriptions exposed to the model. Spellwarden also reports that the public server set grew 73% in 40 days to 28,438, so this metadata will keep changing as the ecosystem expands. The publisher provides a full report, a one-page checklist, and JSON figures under CC BY 4.0.</p>
