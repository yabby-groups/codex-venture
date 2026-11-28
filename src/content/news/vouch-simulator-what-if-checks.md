---
category: "coding"
summaryEn: "The Vouch preprint proposes checking each answer from an AI-generated simulator against the specific rule change and records in the question."
summaryZh: "Vouch 预印本提出给 AI 生成的模拟器逐题做验收，检查每次规则变更是否用在提问指定的记录上。"
tags: ["vouch", "simulation", "testing"]
titleEn: "How do you check a simulator’s next what-if answer?"
titleZh: "模拟器能重放历史，改一条规则后怎么验收？"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-11-29T03:31:24+08:00"
sources: [{"title": "Reproducing History Is Not Enough: Intervention-Level Assurance for LLM-Generated Simulators", "url": "https://arxiv.org/abs/2611.31736"}]
---
<p lang="zh-CN">假设审批门槛只对新申请调整，模拟器即便能准确重放历史，也可能把新规则套到旧申请上。Vouch 预印本提出对每个假设问题的答案单独验收。库把提问转成结构化变更，结合当前程序和记录进行检查，并记录各类变更的通过或失败情况。复用模拟器时，它会重跑相关测试。</p>

<p lang="en">Suppose a new approval threshold applies only to new applications. Even a simulator that replays history accurately could apply the rule to older applications. The Vouch preprint proposes checking each what-if answer individually. The library turns the question into a structured change, checks it against the current program and records, and logs which kinds of changes passed or failed. It reruns relevant tests when the simulator is reused.</p>

<p lang="zh-CN">作者在制造、IT 运维、药房和贷款申请四类工作流中使用了独立核对过的参考答案。把这个思路用到自己的脚本上，可以构造一个手算样本。假设审批只看分数，旧门槛是 70 分，新申请的门槛提高到 80 分。两条申请都得 75 分，新申请低于 80 分，预期拒绝。旧申请仍按 70 分门槛处理，预期维持原来的批准结果。模拟器必须同时输出「新申请拒绝」和「旧申请批准」，这次验收才算通过。<a href="https://arxiv.org/abs/2611.31736">Vouch 预印本</a></p>

<p lang="en">The authors used independently checked reference answers across four kinds of workflows: manufacturing, IT operations, pharmacy, and loan applications. To apply the idea to your own script, build a small example you can work out by hand. Suppose approval depends only on a score, and the cutoff rises from 70 to 80 for new applications. Give both applications a score of 75. The new application falls below 80, so the expected result is rejection. The older application still meets its cutoff of 70, so the expected result is its original approval. The check passes only if the simulator rejects the new application and approves the older one. <a href="https://arxiv.org/abs/2611.31736">Vouch preprint</a></p>
