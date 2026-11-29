---
category: "agents"
summaryEn: "A preprint finds that requiring evidence of task completion can erase much of a web agent’s reported lead without changing its rank. Paired audits give teams a way to check how large the gain is."
summaryZh: "一篇预印本发现，要求执行记录提供完成证据后，网页 Agent 的排名可以保持，领先幅度却可能缩水大半。按任务配对抽查能帮助团队核对改版收益。"
tags: ["web-agents", "evaluation", "benchmarks"]
titleEn: "A web agent can keep its rank while most of its lead disappears"
titleZh: "网页 Agent 排名没变，领先幅度却可能缩水大半"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-30T05:03:08+08:00"
sources: [{"title": "Same Executions, Different Gaps: Judgment Rules in Web-Agent Evaluation", "url": "https://arxiv.org/abs/2611.30190"}]
---
<p lang="zh-CN">给同一批网页 Agent 执行记录重新打分，只改完成判定规则，就可能让原先的领先幅度大幅缩水，排名却维持原样。Zelong Wang、Weiyue Li、Fei Xue 和 Junru Zhu 在 11 月 23 日提交的预印本中发现，从判断任务「可能已完成」改为要求记录中有完成证据，可以抹去大部分领先幅度。把无法确认完成的任务与有证据表明失败的任务分开后，这种现象仍然存在。<a href="https://arxiv.org/abs/2611.30190">论文</a></p>

<p lang="en">Rescoring the same web agent runs under a different completion rule can shrink a lead substantially while leaving the ranking intact. In a preprint submitted November 23, Zelong Wang, Weiyue Li, Fei Xue, and Junru Zhu found that requiring recorded evidence of completion, instead of judging whether completion was likely, could erase most of a lead. The effect persisted when they separated unresolved cases from documented failures. <a href="https://arxiv.org/abs/2611.30190">Paper</a></p>

<p lang="zh-CN">如果团队想知道新版到底进步了多少，抽查时可以按任务配对，同时查看两个版本留下的记录，看它们是否把任务要求、涉及的对象和观察到的结果对应起来。作者在四套已发布的执行系统上报告，用同一批 50 对参考标签拟合回归模型，相比直接用配对样本估算，降低了成功率差值的估计误差。</p>

<p lang="en">To measure how much a new version improved, audit both versions on the same sampled tasks and check whether the records connect each requirement to the relevant object and observed result. Across four released execution systems, the authors report that fitting a regression model on the same 50 labeled task pairs reduced the error in the estimated success-rate gap compared with estimating it directly from the paired sample.</p>
