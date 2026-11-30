---
category: "agents"
summaryEn: "A source-code audit found that grading rules shaped some of SkillsBench’s largest gains. Across 7,554 public trials, no task-level drop reached statistical significance after correction for multiple testing."
summaryZh: "一项源码审计发现，评分规则影响了 SkillsBench 的部分高增幅结果。对 7,554 次公开试验的重分析经多重检验校正后，没有发现统计显著的单项任务降幅。"
tags: ["skillsbench", "agent-skills", "evaluation"]
titleEn: "SkillsBench audit finds that graders shaped some of the biggest skill gains"
titleZh: "SkillsBench 审计发现，部分 Skill 的高增幅取决于评分器"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-30T12:35:17+08:00"
sources: [{"title": "What Does Skill Lift Actually Measure? A Source-Code-Level Audit and Noise-Aware Reanalysis of SkillsBench", "url": "https://arxiv.org/abs/2611.33943"}]
---
<p lang="zh-CN">SkillsBench 有三项任务在加载 Skill 后平均多拿了 74.6 个百分点。Haozhe Zhang 和 Zhen Long 在 11 月 25 日提交的预印本中审计了基准的源代码，在其中两项任务上通过受控验证确认了结果对评分器的依赖，并发现第三项任务的操作定义存在缺口。作为参照，作者在完整重分析中的平均增幅是 18.7 个百分点。</p>

<p lang="en">Three SkillsBench tasks gained an average of 74.6 percentage points with skills enabled. In a preprint submitted November 25, Haozhe Zhang and Zhen Long audited the benchmark’s source code, verified in controlled checks that two of those results depended on the grader, and found a gap in how the third task was operationally defined. Across the full reanalysis, the average gain was 18.7 percentage points.</p>

<p lang="zh-CN">作者把 7,554 次公开试验整理成 1,421 个配对的配置与任务组合。每个组合下，每种条件最多运行三次。汇总结果经多重检验校正后，没有任何单项任务的降幅达到统计显著。审计还发现，四项任务的 Skill 目录只是占位，其中一种执行框架在大多数运行中还额外加载了 48 个内置 Skill。</p>

<p lang="en">The authors grouped 7,554 public trials into 1,421 paired configuration–task combinations, with at most three runs per condition in each pair. In the pooled analysis, no task-level decline reached statistical significance after correction for multiple testing. The audit also found placeholder skill directories in four tasks and an execution harness that added 48 built-in skills in most runs.</p>

<p lang="zh-CN">团队评估自己的 Skill 时，可以先记录两组实际加载的内容，再检查评分器是否把某项特定产物当作任务完成的必要条件。遇到一次跌分，先用同一配置多跑几次，再决定是否下线。<a href="https://arxiv.org/abs/2611.33943">阅读预印本</a></p>

<p lang="en">When evaluating a team skill, log what each group actually loads and check whether the grader requires a particular artifact to count the task as complete. If the score drops in one run, repeat the same configuration before deciding whether to retire the skill. <a href="https://arxiv.org/abs/2611.33943">Read the preprint</a></p>
