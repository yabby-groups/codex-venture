---
category: "agents"
summaryEn: "UnCoBench separates off-target answers, missing details, and silence. Across ten models, similar performance with reliable teammates could hide differences when replies became unreliable."
summaryZh: "UnCoBench 把答偏、答漏和不回复分开测试。十个参测模型中，有些在队友可靠时得分相近，遇到不可靠回复时却表现不同。"
tags: ["uncobench", "multi-agent", "evaluation"]
titleEn: "A subagent replied. Did the lead agent get the evidence it needed?"
titleZh: "子 Agent 回了消息，主 Agent 拿到所需证据了吗？"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-11-30T11:15:50+08:00"
sources: [{"title": "Beyond Perfect Teammates: Multi-Agent Collaboration with Unreliable Colleagues", "url": "https://arxiv.org/abs/2610.16117"}]
---
<p lang="zh-CN">子 Agent 发回一条消息，依赖项就算解决了吗？陈璜等人的 UnCoBench 把委派故障分成三类：回答偏离问题、回答缺少关键信息，以及没有回复。作者在 11 月 23 日修订的预印本中报告，十个参测模型里，有些模型在队友可靠时表现相近，遇到不可靠回复时却拉开了差距。交互记录里经常出现主 Agent 漏掉纠正性追问的情况。</p>

<p lang="en">A subagent has sent a reply. Is the dependency resolved? Chen Huang and colleagues built UnCoBench around three delegation failures: an off-target answer, an answer missing key information, and no reply at all. In their November 23 preprint revision, the authors report that some of the ten models performed similarly with reliable teammates but differed when replies became unreliable. The interaction traces showed that lead agents frequently omitted corrective follow-up questions.</p>

<p lang="zh-CN">给自己的委派流程写测试时，可以让同一个任务分别遇到这三种故障。检查主 Agent 会不会重新问清答偏的问题、针对缺失信息补问，或在没有回复时把依赖标记为未解决。分别记录补救动作和最终答案，就能看出故障是在哪一步漏过去的。论文报告的是基准任务里的表现，你的工作流可以用自己的任务做同样的检查。</p>

<p lang="en">To test your own delegation flow, run the same task under each of those three conditions. Check whether the lead agent restates an off-target question, asks for the missing detail, or marks a silent dependency as unresolved. Record the recovery action alongside the final answer so you can see where the failure slipped through. The paper reports results on benchmark tasks, and the same checks can be applied to tasks from your own workflow.</p>
