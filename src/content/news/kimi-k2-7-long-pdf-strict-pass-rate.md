---
category: "models"
summaryEn: "Post-training more than doubled Kimi-K2.7’s strict pass rate in one long-document evaluation. Around three-quarters of the answers still missed at least one requirement."
summaryZh: "一次长文档评测中，后训练让 Kimi-K2.7 的严格通过率翻了一倍多，仍有约四分之三的答案漏掉至少一项要求。"
tags: ["long-context", "pdf", "evaluation", "kimi"]
titleEn: "With a 262K-token window, Kimi-K2.7 fully passes about a quarter of PDF tasks"
titleZh: "26 万 token 窗口下，Kimi-K2.7 完整答对约四分之一的专业 PDF 任务"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-11-29T21:16:02+08:00"
sources: [{"title": "Post-Training Agents for Long-Document Reasoning", "url": "https://arxiv.org/abs/2611.30090"}]
---
<p lang="zh-CN">在 262,144 token 的上下文窗口下，Kimi-K2.7 后训练后在 100 道专业 PDF 留出任务上的严格通过率从 11.0% 升至 24.5%。Sushant Mehta、Logan Ritchie 和 Edwin Chen 在 11 月 23 日提交的预印本中报告了这个结果。按他们的计分方式，答案必须满足该题的每一项要求才算通过。同期平均输出 token 数基本持平。</p>

<p lang="en">With a 262,144-token context window, post-training raised Kimi-K2.7’s strict pass rate from 11.0% to 24.5% on 100 held-out professional PDF tasks. Sushant Mehta, Logan Ritchie, and Edwin Chen reported the result in a preprint submitted on November 23. A response passed only if it met every criterion for the task. Average output token count stayed roughly flat.</p>

<p lang="zh-CN">在作者更大的企业文档任务集合中，约三分之一的任务主要依赖图表、图纸或地图，70.9% 需要至少两步推理。给自己的 PDF 助手做验收时，可以用常见文档出三类题，分别要求跨页取证、读取图示和串联多步推理。给每道题列清必答项，逐项核对，再统计所有要求都满足的题目占比。</p>

<p lang="en">In the authors’ larger enterprise document collection, about a third of tasks relied primarily on charts, drawings, or maps, and 70.9% required at least two reasoning steps. To evaluate your own PDF assistant, use documents you routinely handle to write questions that require evidence across pages, interpretation of visuals, and multi-step reasoning. List the required elements for each answer, check them individually, and report the share of tasks that meet every requirement.</p>
