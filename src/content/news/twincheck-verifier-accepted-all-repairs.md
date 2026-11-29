---
category: "agents"
summaryEn: "TwinCheck’s full policy raised success by 13.2 percentage points on its primary task set. The verifier accepted every proposed repair, giving teams a reason to measure its contribution separately."
summaryZh: "TwinCheck 的完整策略在主要任务集上提高了 13.2 个百分点。复核模型接受了全部候选修正，评估复核层时值得单独测量这一步的贡献。"
tags: ["tool-agents", "verification", "benchmarks"]
titleEn: "TwinCheck rescued 37 tasks, and its verifier rejected no proposed repairs"
titleZh: "TwinCheck 救回 37 个任务，复核模型没有驳回任何候选修正"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-29T20:32:14+08:00"
sources: [{"title": "TwinCheck: Evidence-Grounded Negative-Twin Verification for Stateful Tool Agents", "url": "https://arxiv.org/abs/2609.26911"}]
---
<p lang="zh-CN">TwinCheck v3 的作者在 BFCL V4 的 159 个主要多轮任务上，将 GPT-5.6 Sol 在这组任务中的成功率从 45.3% 提高到 58.5%。完整策略救回了 21 个任务，作者未观察到原本成功的任务变成失败。把主要集和条件扩展合起来看，37 次挽救都属于同一种逆操作修正，复核模型接受了全部构造出的候选修正。</p>

<p lang="en">On 159 primary BFCL V4 multi-turn tasks, the authors of TwinCheck v3 raised GPT-5.6 Sol’s task success rate from 45.3% to 58.5%. The full policy rescued 21 tasks, with no observed cases of a previously successful task becoming a failure. Across the primary set and a conditional extension, all 37 rescues followed the same inverse-action repair pattern. The verifier accepted every candidate repair the policy constructed.</p>

<p lang="zh-CN">TwinCheck 根据调用轨迹里的证据提出替代动作，再做结构检查，并交换候选顺序比较两次。评测通过精确回放固定原 Agent 的响应和动作，直到第一次接受替换。团队评估自己的复核层时，可以沿用这种配对方法，再加入仅使用修正规则的对照，分别记录提出了哪些修正、复核挡下了哪些候选，以及原本成功的任务是否出现退化。</p>

<p lang="en">TwinCheck uses evidence from the tool-call trace to propose an alternative action, checks its structure, and asks the verifier to compare the two actions in both orders. The evaluation used exact replay to hold the original agent’s responses and actions fixed until the first accepted replacement. Teams evaluating their own review layer can use the same paired approach, add a repair-rule-only comparison, and log the proposed repairs, the verifier’s rejections, and any regressions on previously successful tasks.</p>
