---
category: "agents"
summaryEn: "PegasusAI Studio tested 21 open-weight models on 17 tasks. Five scored similarly in the first round, making response time a useful shortlist criterion before repeated trials."
summaryZh: "PegasusAI Studio 用 17 项任务评估了 21 个开放权重模型。首轮前五名得分接近，响应时间可以帮助筛出值得复测的候选。"
tags: ["pegasusai-studio", "agent-skills", "open-weight-models", "evaluation"]
titleEn: "Pegasus’s top five open-weight models scored similarly, but median response times varied twelvefold"
titleZh: "Pegasus 评测前五名得分接近，中位响应时间相差 12 倍"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-11-29T11:15:42+08:00"
sources: [{"title": "Evaluating Frontier-Model Agent Skills with Open-Weight Models in a Science Gateway", "url": "https://arxiv.org/abs/2611.31480"}]
---
<p lang="zh-CN">在 PegasusAI Studio 的首轮评测中，得分最高的五个开放权重模型成绩接近，最快和最慢的中位响应时间却相差 12 倍。Komal Thareja、Mats Rynge、Anirban Mandal 和 Ewa Deelman 在 11 月 23 日提交的预印本中报告，他们用评测程序模拟用户操作真实的科研网关，在 17 项任务上比较了 21 个开放权重模型。首轮每个模型在每项任务上只跑了一次，这组成绩适合初筛。</p>

<p lang="en">In the first round of PegasusAI Studio’s evaluation, the five highest-scoring open-weight models scored similarly, but the slowest median response time was 12 times the fastest. In a preprint submitted on November 23, Komal Thareja, Mats Rynge, Anirban Mandal, and Ewa Deelman report using a test harness to interact with the live science gateway as a user would, comparing 21 open-weight models across 17 tasks. Each model got one run per task in that round, making the scores useful for an initial shortlist.</p>

<p lang="zh-CN">重复试验中，参与复测的三个开放权重模型里，表现最好的一个在工作流构建上得分 0.76，Claude 得分 0.82。作者把反复出现的失败反馈给负责维护技能的模型，评测最终促成了五处技能修改。这些分数只反映 Pegasus 的工作流任务。迁移自己的技能时，可以沿用这套筛选顺序：在同一组日常任务上同时记录产出质量和响应时间，再对入围模型复测，用反复出现的失败定位值得修改的技能说明。</p>

<p lang="en">In repeated trials, the best of the three open-weight models retested scored 0.76 on workflow construction, compared with 0.82 for Claude. The authors fed recurring failures back to the model maintaining the skills, and the evaluation led to five changes. Those scores apply to Pegasus workflow tasks. If you’re moving your own skills to a different model, track output quality and response time on the same set of everyday tasks, then rerun the finalists and use recurring failures to identify skill instructions worth revising.</p>
