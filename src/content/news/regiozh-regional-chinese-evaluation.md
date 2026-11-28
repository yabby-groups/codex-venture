---
category: "models"
summaryEn: "RegioZH found a 29.4-point gap between two regional question sets, giving teams that build Chinese-language support assistants a reason to test local expressions separately."
summaryZh: "RegioZH 在两组地区题目之间测到 29.4 个百分点的准确率差距。做跨地区中文客服的团队，可以把本地表达单独抽样、单独计分。"
tags: ["evaluation", "chinese", "localization"]
titleEn: "RegioZH finds a 29.4-point gap between two regional Chinese test sets"
titleZh: "RegioZH 中文评测中，两组地区题目的准确率相差 29.4 个百分点"
editorial: {"score": 79, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T03:15:34+08:00"
sources: [{"title": "RegioZH: Unveiling Comprehension Disparities across Regional Chinese Varieties in LLMs", "url": "https://arxiv.org/abs/2611.31262"}]
---
<p lang="zh-CN">RegioZH 把地区中文表达做成了 2,607 道词汇推理选择题，覆盖中国大陆、台湾、香港、新加坡和马来西亚。在作者对 11 个模型的零样本评测中，台湾与新加坡题目的平均准确率相差 29.4 个百分点。题目涵盖俚语、语言混用和礼貌用语等容易被通用中文测试合并计分的表达。</p>

<p lang="en">RegioZH puts regional Chinese usage into 2,607 multiple-choice questions on lexical reasoning across mainland China, Taiwan, Hong Kong, Singapore, and Malaysia. In the authors’ zero-shot evaluation of 11 models, average accuracy differed by 29.4 percentage points between the Taiwan and Singapore question sets. The benchmark covers expressions that a general Chinese test might score together, including slang, code-mixing, and conventions of politeness.</p>

<p lang="zh-CN">作者还在五个模型上试了角色设定和结构化推理提示，只在部分条件下看到改善。做跨地区客服时，可以请当地同事为每个服务市场各补一小组常用表达，按地区和表达类型分别计分，再检验提示调整能否补上具体缺口。论文的数字来自选择题，实际客服表现需要用对话另测。<a href="https://arxiv.org/abs/2611.31262">arXiv 预印本</a></p>

<p lang="en">The authors also tried persona and structured reasoning prompts on five models and saw gains in some settings. For a support assistant serving several markets, ask local colleagues for a small set of common expressions from each market. Score them by region and expression type, then check whether prompt changes close specific gaps. The paper’s numbers come from multiple-choice questions. Real support performance calls for separate conversation tests. <a href="https://arxiv.org/abs/2611.31262">arXiv preprint</a></p>
