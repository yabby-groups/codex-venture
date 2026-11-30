---
category: "agents"
summaryEn: "A preprint finds disagreements across parser and validator configurations. For gateway maintainers, the code-review question is whether approval, execution, and auditing share the same validated arguments."
summaryZh: "一篇预印本发现，不同解析器和校验器对同一输入可能有不同理解。网关代码审查可以据此核对审批、执行和审计是否共用同一份已验证参数。"
tags: ["agent-security", "tool-calling", "mcp"]
titleEn: "Does your agent execute the same arguments it approved?"
titleZh: "Agent 执行的参数，还是审批通过的那一份吗？"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-30T13:05:29+08:00"
sources: [{"title": "Oops!... I Parsed It Again: Tool-Call Smuggling Against LLM Agents", "url": "https://arxiv.org/abs/2611.30624"}]
---
<p lang="zh-CN">Agent 的审计日志显示某次工具调用获批，执行器实际理解的参数却可能不同。Igor Santos-Grueiro 和 Daniel Romero-Ruiz 在 2026 年 11 月 23 日提交的预印本中比较了 17 种固定版本的解析器和校验器配置。作者报告，多数组合对至少一些输入的解读有分歧，并在评测任务中观察到审批记录与实际动作不一致。</p>

<p lang="en">An agent’s audit log can show that a tool call was approved even when the executor interprets its arguments differently. In a preprint submitted on November 23, 2026, Igor Santos-Grueiro and Daniel Romero-Ruiz compared 17 pinned parser and validator configurations. The authors report that most pairs disagreed on at least some inputs, and that approved calls and actual actions diverged in their evaluation tasks.</p>

<p lang="zh-CN">维护 Agent 或 MCP 网关时，可以沿着一次工具调用核对，审批、执行和审计是否都绑定到同一份经过严格验证的结构化参数。如果各层分别解析原始输入，就要检查下游是否会重新解释已经获批的参数。论文报告的是所测配置和任务中的结果，具体系统仍需按自己的调用链核查。</p>

<p lang="en">If you maintain an agent or MCP gateway, trace one tool call through your code. Check whether approval, execution, and auditing are all bound to the same strictly validated argument object. If layers parse the raw input independently, check whether a downstream component can reinterpret arguments after approval. The paper reports results for the configurations and tasks it tested. Review your own call path to establish how it behaves.</p>
