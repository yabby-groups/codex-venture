---
category: "models"
summaryEn: "On receipt and contract benchmarks, the lowest token probability in each extracted field flagged errors better than verbal confidence. Teams with access to output log probabilities can try it as a review ranking."
summaryZh: "在收据和合同基准上，字段里最低的 token 概率比模型口头自评更能区分错误。能取得输出对数概率的团队可以用它给人工复核排序。"
tags: ["document-extraction", "vision-language-models", "human-review"]
titleEn: "Which extracted field should you check first? Look at its least likely token"
titleZh: "单据抽取该先复核哪个字段？看字段里概率最低的 token"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-29T23:31:46+08:00"
sources: [{"title": "Could This BE Any More Wrong? Teaching VLMs to Know What They Don't Know in Document Extraction", "url": "https://arxiv.org/abs/2611.30119"}]
---
<p lang="zh-CN">视觉语言模型从扫描件里抽出金额或日期后，字段里概率最低的输出 token 可以用来决定先复核哪个值。11 月 24 日公布的一项预印本把输出 token 的对数概率对齐到 JSON 字段值。作者在 CORD v2 收据与 Kleister NDA 保密协议两个基准上评估了三个视觉语言模型家族。用字段最低 token 概率识别错误，AUROC 为 0.74–0.91，模型口头自评的 AUROC 为 0.53–0.56。<a href="https://arxiv.org/abs/2611.30119">论文摘要</a></p>

<p lang="en">When a vision-language model extracts an amount or date from a scan, the lowest-probability token in that field can help decide what to review first. In a preprint announced on November 24, researchers aligned output token log probabilities with the values in the model’s JSON. Across three model families evaluated on CORD v2 receipts and Kleister NDA contracts, the lowest token probability per field yielded an error-detection AUROC of 0.74–0.91. The models’ verbal confidence yielded 0.53–0.56. <a href="https://arxiv.org/abs/2611.30119">Paper abstract</a></p>

<p lang="zh-CN">如果推理接口会返回输出 token 的对数概率，可以先把最低分的字段排到人工复核队列前面。AUROC 衡量的是分数区分正确与错误字段的能力。要自动决定哪些字段进入复核队列，可以用自己已标注的单据，查看各阈值会送审多少字段、又会漏掉多少错误。</p>

<p lang="en">If your inference API returns output token log probabilities, you can put the lowest-scoring fields at the front of the review queue. AUROC measures how well the score distinguishes correct from incorrect fields. To set a cutoff for automatic routing, use your own labeled documents to see how many fields each threshold sends to review and how many errors it misses.</p>
