---
category: "agents"
summaryEn: "Only 3 of 16 models beat a fixed buying rule in a wholesale simulation. SMB Bench gives teams a way to score diagnosis, timely action, and business outcomes separately."
summaryZh: "在批发经营模拟中，16 个模型只有 3 个胜过固定采购规则。SMB Bench 提供了一种验收思路，把发现问题、及时行动和经营结果分开计分。"
tags: ["smb-bench", "agent-evaluation", "automation"]
titleEn: "Agents spotted purchasing problems but often acted too late"
titleZh: "Agent 在笔记里找到了问题，采购却没及时改"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-29T19:03:19+08:00"
sources: [{"title": "Measuring and Teaching Language Model Agents to Act on Delayed Consequences", "url": "https://arxiv.org/abs/2611.28158"}]
---
<p lang="zh-CN">在 SMB Bench 的 90 天批发经营模拟中，模型常在笔记里写下相关诊断，却没能及时调整后续采购。预印本作者报告，参与评估的 16 个前沿模型中，只有 3 个胜过一条固定采购规则。这项研究设置了 18 个成对的因果任务，并汇集了 859 次运行的轨迹。</p>

<p lang="en">In SMB Bench’s 90-day wholesale simulation, models often noted the relevant diagnosis without adjusting their subsequent purchases in time. The preprint authors report that only 3 of the 16 frontier models they evaluated beat a fixed purchasing rule. The study uses 18 causally paired tasks and a dataset of traces from 859 runs.</p>

<p lang="zh-CN">模拟里的缺货会掩盖没能成交的到店需求，少发货的客户可能几周后才减少订货。给有采购权限的 Agent 做验收时，可以据此分开记录三件事：它何时发现问题、是否在下一次相关采购前改变动作，以及经营指标是否优于固定规则。论文报告的是模拟经营结果，这套评分方式可以用来设计自己的验收测试。</p>

<p lang="en">In the simulator, stockouts hide unmet walk-in demand, and customers who receive short shipments may order less weeks later. For an agent with purchasing authority, that suggests three separate acceptance checks: when it spotted the problem, whether it acted before the next relevant purchase, and whether the business outcome beat the fixed rule. The paper reports simulation results, which can inform the design of a team’s own acceptance tests.</p>
