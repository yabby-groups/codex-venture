---
category: "agents"
summaryEn: "With the predicted actor and step held fixed, RecordRoute’s local diagnosis reached 77.47% pooled joint accuracy versus 69.28% using the full trace."
summaryZh: "固定执行者和步骤的预测后，RecordRoute 用选中记录做局部诊断，汇总联合准确率达到 77.47%，全轨迹诊断为 69.28%。"
tags: ["agent-evaluation", "debugging", "recordroute"]
titleEn: "To diagnose an agent failure, start with the step that changed the outcome"
titleZh: "排查 Agent 失败，先找最早改变结果的那一步"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-11-29T05:15:55+08:00"
sources: [{"title": "RecordRoute: Auditing Agent Failures with Localization-Guided Diagnosis", "url": "https://arxiv.org/abs/2611.33022"}]
---
<p lang="zh-CN">同一条 Agent 失败轨迹，先定位关键一步，再判断它错在哪里，可能比通读整段日志更准。11 月 25 日公布的 RecordRoute 预印本先在同一轨迹中给记录排序，从选中的记录确定执行者和步骤，再依据这条记录的文本和元数据判断错误类型。在使用受控注入错误的 Who&amp;When Pro 上，作者固定了执行者和步骤的预测，比较两种诊断方式。局部诊断的汇总联合准确率为 77.47%，读取全轨迹的诊断为 69.28%。</p>

<p lang="en">To diagnose an agent failure, identifying the decisive step first can work better than examining the whole log. In the RecordRoute preprint, announced November 25, the method ranks records from the same run, takes the actor and step from the selected record, and uses that record’s text and metadata to classify the error. On Who&amp;When Pro, which uses controlled error injections, the authors held the actor and step predictions fixed. Pooled joint accuracy was 77.47% with local diagnosis and 69.28% with full-trace diagnosis.</p>

<p lang="zh-CN">作者还在 TraceElephant 和 CatchBench POST 的自然失败记录上报告了定位优势。做复盘时，可以先标注最早改变结果的动作和执行者，再把该步的文本、工具返回和元数据放到一起判断错误类型。分别检查这两项，就能看出分歧出在选错了步骤，还是对同一步的错误性质判断不同。</p>

<p lang="en">The authors also reported better localization on naturally occurring failures from TraceElephant and CatchBench POST. In a postmortem, mark the earliest action that changed the outcome and who took it. Then review that step’s text, tool response, and metadata to classify the failure. Checking those judgments separately shows whether reviewers picked different steps or disagreed about what went wrong at the same step.</p>
