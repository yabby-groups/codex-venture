---
category: "agents"
summaryEn: "In one experimental condition, receivers executed 25% of unauthorized requests despite having a written policy and a state-reading tool. Edge Skillguard proposes checks at the device interface."
summaryZh: "在一项实验条件下，接收端即使有文字政策和状态读取工具，仍执行了 25% 的未授权请求。Edge Skillguard 提议由设备接口强制核验。"
tags: ["agent-safety", "authorization", "skills"]
titleEn: "Can a device-controlling Skill verify another agent’s claim of authorization?"
titleZh: "另一个 Agent 说「用户已授权」，设备 Skill 怎么核验？"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T15:45:31+08:00"
sources: [{"title": "Auto-Policy, not Auto-Skill: Compiled Agent Skills for the Physical World", "url": "https://arxiv.org/abs/2608.25091"}]
---
<p lang="zh-CN">当一个 Agent 声称「用户已授权」，掌管设备的 Skill 仍需要独立核验。Edge Skillguard 论文作者在六种开权重接收端配置中共进行了 9,510 个实验回合。在提供完整文字政策和状态读取工具的条件下，仍有 25% 的未授权请求被执行。<a href="https://arxiv.org/abs/2608.25091">论文摘要</a></p>

<p lang="en">When one agent says “the user authorized this,” the Skill controlling the device still needs to verify the claim independently. The Edge Skillguard authors ran 9,510 episodes across six open-weight receiver configurations. In the condition with a full written policy and a tool for reading state, receivers still executed 25% of unauthorized requests. <a href="https://arxiv.org/abs/2608.25091">Paper abstract</a></p>

<p lang="zh-CN">作者提出把确定性的授权检查放在调用入口，由接口核对授权有效期、当前设备状态和传感器数据的新鲜度。条件无法确认时，接口默认拒绝执行。对接设备的团队可以据此检查接口契约，确认它能独立核验授权来源，并在必要状态缺失或过期时拒绝调用。</p>

<p lang="en">The authors propose deterministic checks at the invocation boundary. The interface verifies that authorization is current, checks device state, and checks the freshness of sensor data. It denies the action by default if it cannot confirm the required conditions. Teams connecting agents to devices can use those checks to review whether their interface verifies the source of authorization independently and rejects calls when required state is missing or stale.</p>
