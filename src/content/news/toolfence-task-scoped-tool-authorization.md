---
category: "agents"
summaryEn: "ToolFence checks concrete arguments before an agent acts. In one AgentDojo configuration, attack success fell from 21.2% to 0%, with a two-percentage-point decline in clean-task utility."
summaryZh: "ToolFence 在 Agent 执行动作前核对实际参数。在一组 AgentDojo 配置上，攻击成功率从 21.2% 降到 0%，正常任务效用下降 2 个百分点。"
tags: ["agent-security", "authorization", "tool-use"]
titleEn: "The agent can send email. Who may it send to for this task?"
titleZh: "Agent 有权发邮件，这次允许发给谁？"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-29T20:32:14+08:00"
sources: [{"title": "ToolFence: Fine-Grained Authorization for Secure Tool-Using LLM Agents", "url": "https://arxiv.org/abs/2609.37196"}]
---
<p lang="zh-CN">给 Agent 开通发邮件权限时，这次任务允许发给谁，也可以成为发送前的一项授权检查。ToolFence v2 的作者把用户请求转换成任务级权限，约束工具、外部效果、参数来源、流程阶段和预算。监控器在执行前检查具体调用及其参数值。</p>

<p lang="en">When an agent can send email, its pre-send authorization check can also ask who it may contact for this particular task. The authors of ToolFence v2 translate user requests into task-scoped permissions covering tools, external effects, argument sources, workflow stages, and budgets. A monitor checks each proposed call and its concrete argument values before execution.</p>

<p lang="zh-CN">在 AgentDojo 的 Qwen3-max 配置上，作者报告攻击成功率从 21.2% 降到 0%，正常任务效用下降 2 个百分点。这组数字对应单一评测配置。评审邮件、聊天或工单写入权限时，可以把目标地址、参数允许取自哪里、当前阶段是否允许写入列成三项检查，放在实际发送或写入之前。</p>

<p lang="en">In the Qwen3-max configuration on AgentDojo, the authors report that attack success fell from 21.2% to 0%, while clean-task utility fell by 2 percentage points. Those figures apply to that benchmark configuration. When reviewing email, chat, or ticket-writing permissions, check the destination, where the arguments may come from, and whether the current workflow stage permits the write before anything is sent or changed.</p>
