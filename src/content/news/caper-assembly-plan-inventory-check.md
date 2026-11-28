---
category: "agents"
summaryEn: "CAPER checks parts usage across assembly steps and flags uncertain assignments for review. Observed inventory overuse fell from nine pairs to zero in the reported IKEA dataset experiment."
summaryZh: "CAPER 跨步骤核对零件总用量，把无法确认的分配留待复核。在论文的 IKEA 数据集实验中，观测到的库存超用配对从 9 降至 0。"
tags: ["assembly-planning", "robotics", "document-automation"]
titleEn: "CAPER checks whether an AI assembly plan uses more parts than the kit contains"
titleZh: "CAPER 检查 AI 写的装配计划会不会用超库存"
editorial: {"score": 75, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T06:45:16+08:00"
sources: [{"title": "CAPER: PartGround and PlanRefine for Reliable Manual-Guided Robotic Assembly Planning", "url": "https://arxiv.org/abs/2611.32986"}]
---
<p lang="zh-CN">模型从说明书生成装配计划时，每一步的零件用量可以单独看起来合理，加总却超过库存。CAPER 把各步骤的说明书依据与对应产品的零件清单对齐，为步骤分配具体编号和数量。复核模块再检查整份计划的库存约束，撤下置信度较低的分配，并把无法确认的零件留给人工复核。</p>

<p lang="en">In an assembly plan generated from a manual, the parts listed for each step can look plausible on their own and still add up to more than the kit contains. CAPER matches evidence from each step of the manual to the product’s parts inventory, assigning specific IDs and quantities. A review module then checks inventory constraints across the plan, removes lower-confidence assignments, and leaves uncertain parts for human review.</p>

<p lang="zh-CN">作者在 IKEA Assembly in the Wild 数据集上报告，复核前后观测到的库存超用配对从 9 降至 0，有限库存一致率为 83.33%。把这个思路用到手册转工单时，可以要求每步保留零件编号、用量和手册出处，再按编号汇总全流程用量。被撤下的分配也应保留待审标记，让复核者知道哪一步仍需确认。</p>

<p lang="en">On the IKEA Assembly in the Wild dataset, the authors report that observed inventory-overuse pairs fell from nine to zero after review and that the finite-inventory consistency rate was 83.33%. To apply the idea when turning a manual into a work order, record the part ID, quantity, and location in the manual for each step, then total usage by part ID across the job. Keep removed assignments flagged so reviewers can see which steps still need confirmation.</p>
