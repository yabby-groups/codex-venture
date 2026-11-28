---
category: "agents"
summaryEn: "FigmaEval pairs scoring criteria with blinded comparisons by professional designers. The setup can be adapted to review two AI-generated versions of a single page."
summaryZh: "FigmaEval 把评分准则和专业设计师的两两盲评结合起来。这种做法也可以缩小到一个页面，用来比较两份 AI 生成稿。"
tags: ["figma", "design-agents", "evaluation"]
titleEn: "How FigmaEval compares two designs that meet the same brief"
titleZh: "两份 AI 设计稿都符合需求，FigmaEval 怎么评？"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-29T02:31:18+08:00"
sources: [{"title": "FigmaEval: A Benchmark for Evaluating AI Agents in Professional UI Design", "url": "https://arxiv.org/abs/2611.32321"}]
---
<p lang="zh-CN">两份 AI 生成的 Figma 稿可以满足同一份需求，却给出不同的视觉层级和组件组合。FigmaEval 固定任务要求和设计素材，把布局、层级和呈现方式留给 Agent 决定。预印本中的基准包含源自真实 Figma 设计文件的 84 项任务和 783 个界面屏幕。</p>

<p lang="en">Two AI-generated Figma designs can meet the same brief while using different visual hierarchies and component combinations. FigmaEval gives agents the same requirements and design resources while leaving decisions about layout, hierarchy, and presentation open. The preprint describes 84 tasks and 783 screens derived from real Figma design files.</p>

<p lang="zh-CN">作者在统一的 Figma Agent 设置下评估了 11 个模型，并制定了覆盖六个维度的 22 项评分准则。专业设计师以盲评方式两两比较生成稿。作者报告，按准则得出的评估结果与设计师偏好有较高一致性。</p>

<p lang="en">The authors evaluated 11 models in a common Figma agent setup and developed 22 scoring criteria across six dimensions. Professional designers compared pairs of outputs in blinded reviews. The authors report substantial agreement between rubric-based assessments and designer preferences.</p>

<p lang="zh-CN">团队可以用一个页面做小规模盲评。给两个 Agent 同一份需求和素材，隐藏模型名，先逐项核对硬性要求，再并排比较首要操作是否醒目、相关组件如何组织，以及整体呈现是否适合页面用途。请评审写下左右选择的一个具体细节，方便团队定位两份方案的差异。</p>

<p lang="en">A team can try a small blind review on a single page. Give two agents the same brief and assets, hide the model names, and check the mandatory requirements first. Then compare how clearly each design surfaces the primary action, groups related components, and suits the page’s purpose. Ask reviewers to name one detail that decided their preference so the team can pinpoint where the designs differ.</p>
