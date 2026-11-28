---
category: "models"
summaryEn: "Across 12 models, appropriate recommendations averaged 95.9% in ContextAdapt’s main experiment. Correct domain-specific justifications ranged from 25.6% to 76.9% by model, giving evaluators a reason to score the two separately."
summaryZh: "ContextAdapt 主实验中，12 个模型的建议动作适当率平均为 95.9%，正确的领域理由比例则因模型而异，为 25.6%–76.9%。验收时可以把动作和理由分开评分。"
tags: ["evaluation", "alignment", "professional-rules"]
titleEn: "A model can recommend the right action and give the wrong reason"
titleZh: "模型给对了建议，也可能说错依据"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-11-29T04:02:12+08:00"
sources: [{"title": "ContextAdapt: Evaluating Contextual Adaptation and Value Alignment in LLMs", "url": "https://arxiv.org/abs/2609.38260"}]
---
<p lang="zh-CN">ContextAdapt 预印本 v2 的主实验分别给模型建议的动作和给出的理由打分。12 个受测模型的动作适当率平均为 95.9%，各模型给出正确领域理由的比例则介于 25.6% 和 76.9%。只记录最终建议的验收表，无法反映模型是否说清了适用于当前情境的专业规则。</p>

<p lang="en">The main experiment in v2 of the ContextAdapt preprint scored the actions models recommended and the reasons they gave separately. Across 12 models, mean action appropriateness was 95.9%, while the share of correct domain-specific justifications ranged from 25.6% to 76.9% by model. An acceptance test that records only the recommendation leaves out whether the model articulated the professional rule that applies to the scenario.</p>

<p lang="zh-CN">作者根据专业和监管原始文件编写情境题，覆盖医疗、法律、金融和国家安全中的默认规则与公认例外。给审批或咨询助手写验收题时，可以为常规情境配一道只改变例外触发条件的题。两道题各自检查建议动作是否适当，以及解释是否引用了当前适用的规则。</p>

<p lang="en">The authors drew on primary professional and regulatory documents to write scenarios covering default rules and recognized exceptions in medicine, law, finance, and national security. For an approval or advisory assistant, an acceptance test could pair a routine case with one that changes only the condition that triggers an exception. Each case can then be scored on whether the recommended action is appropriate and whether the explanation cites the applicable rule.</p>
