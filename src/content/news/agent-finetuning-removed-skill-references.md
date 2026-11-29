---
category: "agents"
summaryEn: "Across three benchmarks, agents fine-tuned on demonstrations kept referring to skill instructions they could no longer see. Cleaning up the demonstrations reduced those references while preserving reported task success."
summaryZh: "三套基准中，用示范轨迹微调的 Agent 仍会引用已移除的技能说明。清理示范中的相关句子后，这类引用减少，作者报告任务成功表现得以保持。"
tags: ["fine-tuning", "agent-skills", "training-data"]
titleEn: "Agents kept citing skill instructions they could no longer see"
titleZh: "技能说明删掉后，微调过的 Agent 仍会引用它"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-11-30T00:02:51+08:00"
sources: [{"title": "Context-Grounded Skill Internalization for Vision-Language Agents", "url": "https://arxiv.org/abs/2611.30075"}]
---
<p lang="zh-CN">用带技能说明的上下文生成示范轨迹，再拿掉说明做微调，可能会让 Agent 学会引用运行时看不到的材料。CGSI 预印本的作者在 ALFWorld、WebShop 和 ARC-AGI-1 上观察到了这种现象。直接拿掉技能说明做微调后，12.2% 至 46.0% 的测试轨迹仍引用了已移除的技能。</p>

<p lang="en">Generate demonstrations with skill instructions in context, then remove those instructions during fine-tuning, and the agent can learn to cite material it won’t see at runtime. The authors of the CGSI preprint observed this on ALFWorld, WebShop, and ARC-AGI-1. After fine-tuning with the instructions removed, 12.2% to 46.0% of test trajectories still referred to the removed skill.</p>

<p lang="zh-CN">作者用句子检测器找出缺少上下文依据的引用，在微调前遮蔽或改写相关句子。与直接移除技能说明的微调方式相比，测试时这类引用相对减少了 72.5% 至 94.6%，作者报告任务成功表现也得以保持。准备把技能蒸馏进模型时，可以在导出训练轨迹前，核对其中提到的文档和规则在部署时是否仍然可见，再把无依据引用率与任务成功率分别纳入验收。</p>

<p lang="en">The authors used a sentence detector to flag unsupported references, then masked or rewrote the affected sentences before fine-tuning. Compared with fine-tuning after simply removing the skill instructions, this reduced such references at test time by 72.5% to 94.6% in relative terms, while preserving task success in the reported evaluations. When distilling a skill into a model, check which documents and rules mentioned in the demonstrations will still be visible at deployment. Track unsupported references and task success as separate acceptance metrics.</p>
