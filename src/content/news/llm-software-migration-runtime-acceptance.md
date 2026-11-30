---
category: "coding"
summaryEn: "A survey of LLM-assisted migration finds that studies commonly rely on builds, supplied tests, and proxy measures. For a repository migration, replaying a critical user path gives reviewers a separate record of runtime behavior."
summaryZh: "一项综述发现，LLM 辅助迁移研究常用构建、给定测试或间接指标验收。迁移整个仓库时，重跑一条关键用户路径，可以为评审补上一份独立的运行行为记录。"
tags: ["software-migration", "coding-agents", "evaluation"]
titleEn: "The AI-migrated app builds. Which user paths still behave the same?"
titleZh: "AI 迁移后的应用能构建了，哪些用户操作还和原来一样？"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-11-30T11:15:50+08:00"
sources: [{"title": "LLM-Assisted Software Migration: from Module-Level Transformation to Repository-Level Integration", "url": "https://arxiv.org/abs/2611.29942"}]
---
<p lang="zh-CN">Yanan Zhang 等人在 11 月 23 日提交的综述中梳理了 96 份资料。46 篇直接研究软件迁移，其中 30 篇面向整个仓库。作者发现，常见的验收依据仍集中在构建结果、给定测试，以及静态分析或模型评分等间接指标。编译、视觉相似度、测试结果和实际运行行为衡量的是不同属性，综述因此提醒读者留意每个成功率的具体口径。</p>

<p lang="en">In a survey submitted November 23, Yanan Zhang and colleagues reviewed 96 sources. Of the 46 studies directly about software migration, 30 targeted repositories. The authors found that acceptance commonly relied on build results, supplied tests, and proxies such as static analysis or model-based scoring. Compilation, visual similarity, test outcomes, and runtime behavior measure different properties, so the survey calls attention to what each reported success rate actually measures.</p>

<p lang="zh-CN">用编码 Agent 迁移应用时，可以在动工前选一条关键用户路径，记录旧版的输出和副作用，比如保存表单后返回什么、写入了哪些数据。迁移后用同一组输入重跑，把两版的行为对照单独记在验收记录里。这样，评审者看到构建和测试通过时，也能查到哪些实际行为做过对照。</p>

<p lang="en">When using a coding agent to migrate an app, pick a critical user path before the work begins and capture the old version’s outputs and side effects, such as what saving a form returns and what data it writes. Replay the same inputs after migration and record the behavior comparison separately in the acceptance notes. Reviewers can then see which runtime behaviors were checked alongside the passing build and tests.</p>
