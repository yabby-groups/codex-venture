---
category: "models"
summaryEn: "A black-box watermark test worked on a local reference implementation but detected nothing in ten initial configurations on Claude. A revised test found a signal on Fable, but selective refusals left the audit inconclusive."
summaryZh: "黑盒水印检测在本地参考实现上奏效，却在 Claude 上连续十组配置未检出。改版测试在 Fable 上测到信号，但选择性拒答让审计仍无法下结论。"
tags: ["watermarking", "model-evaluation", "text-provenance"]
titleEn: "Claude’s watermark audit shows the limits of a negative result"
titleZh: "Claude 水印审计十组配置未检出，阴性结果能说明什么？"
editorial: {"score": 75, "tier": "standard", "audience": "adjacent"}
published: "2026-11-30T15:03:01+08:00"
sources: [{"title": "Watermark Claims Under Test: Lessons from Auditing a Production LLM", "url": "https://arxiv.org/abs/2611.29018"}]
---
<p lang="zh-CN">在 Felix Desyatirikov 11 月 21 日提交的预印本中，一种已发表的 Red-Green 文本水印黑盒检测方法，在相近样本量下能检出本地参考实现的水印，对供应商称带有水印的 Claude 进行检测时，十组初始配置却都未达到检出门槛。本地对照表明检测能在参考实现上奏效，但它在参数未公开的部署模型上是否有效，仍有待验证。</p>

<p lang="en">In a preprint submitted November 21, Felix Desyatirikov reports that a published black-box test for Red-Green text watermarks detected a watermark in a local reference implementation at comparable sample sizes. All ten initial configurations fell short of the detection threshold on Claude, which its provider says is watermarked. The local control showed that the test could work on the reference implementation. Its validity on the deployed model, whose watermark parameters were undisclosed, remained uncertain.</p>

<p lang="zh-CN">改版检测在 Claude Fable 上测到了随上下文变化的偏移，两个同系列对照模型都没有出现这一现象。但模型的选择性拒答使评测无法按预注册规则得出结论，偏移是否来自水印也未确定。审读这类报告时，可以先看两项细节：对照验证的是哪种实现，以及拒答样本怎样计入试验，是否影响原先约定的判定条件。</p>

<p lang="en">A redesigned test found a context-dependent shift in Claude Fable that did not appear in two sibling models used as controls. Selective refusals prevented the audit from reaching a conclusion under its preregistered rules, and the source of the shift remains unresolved. When reading a report like this, check which implementation the controls validate and how the study accounts for refusals, including whether they affect the conditions for making a call.</p>
