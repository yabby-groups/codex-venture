---
category: "agents"
summaryEn: "IntentFlow checks whether each tool destination is authorized for the current task. It reduced successful attacks in a labeled synthetic benchmark, with the remaining successes involving content or payload fields."
summaryZh: "IntentFlow 在工具调用前检查收件人、目标文件等参数是否符合本次授权。在带有预设标签的合成测试中，攻击成功率下降，剩余成功案例均涉及内容或载荷字段。"
tags: ["tool-calling", "authorization", "agent-security"]
titleEn: "IntentFlow checks whether an agent is authorized to use a trusted address"
titleZh: "可信地址也要核对本次授权，IntentFlow 把检查放在工具调用前"
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-11-30T14:06:18+08:00"
sources: [{"title": "Intent-Conditioned Argument Mediation for Tool-Using LLM Agents: Blocking Trusted-but-Unauthorized Arguments", "url": "https://arxiv.org/abs/2611.30745"}]
---
<p lang="zh-CN">Agent 从可信通讯录里找到一个真实地址，发信前还要确认用户授权的是这位收件人。Yulliwas Ameur、Miqeas Pedro Mendes 和 Samia Bouzefrane 在 11 月 23 日提交的预印本中提出 IntentFlow，把检查层放在规划器与工具之间。它对收件人、目标文件等决定操作范围的参数，分别检查来源和本次任务的授权。</p>

<p lang="en">An agent can find a real email address in a trusted directory and still need to check whether the user authorized sending to that recipient. In a preprint submitted on November 23, Yulliwas Ameur, Miqeas Pedro Mendes, and Samia Bouzefrane present IntentFlow, a layer between the planner and its tools. It checks both the provenance and the task-specific authorization of arguments that determine where an action takes effect, such as a recipient or a destination file.</p>

<p lang="zh-CN">在 200 个合成攻击测试中，作者报告，仅检查来源时的攻击成功率为 50.5%，加入意图检查后为 12.0%（95% 置信区间 8.2% 至 17.2%）。测试使用了预先标注的用户意图和注入信息，剩余成功案例均涉及内容或载荷字段。评审邮件或文件工具的权限时，可以据此问两个具体问题：目标是否在本次授权范围内，正文或写入内容又由哪一层检查？</p>

<p lang="en">Across 200 synthetic attack cases, the authors report that the attack success rate fell from 50.5% with provenance checks alone to 12.0% with intent checks added (95% CI 8.2% to 17.2%). The test used pre-labeled user intent and injection information, and every remaining success involved a content or payload field. That gives developers reviewing email or file tools two concrete questions to ask. Is the destination authorized for this task, and which layer checks the message body or the content being written?</p>
