---
category: "models"
summaryEn: "On unseen FunnyBirds classes, a design that reads parts from separate crops issued certificates for 52% of images at 0.4% reported risk. The study identifies a shortcut to test before using part evidence for automatic approval."
summaryZh: "在 FunnyBirds 未见类别上，逐部件裁图的方案为 52% 的图像出具分类证书，报告风险为 0.4%。研究指出了依据部件证据自动放行前值得检查的共现捷径。"
tags: ["computer-vision", "interpretability", "evaluation"]
titleEn: "A vision classifier can borrow one part’s clues to misread another"
titleZh: "视觉分类器会借用其他部件的线索，读错眼前的部件"
editorial: {"score": 78, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T13:46:03+08:00"
sources: [{"title": "What You See Is What You Certify: Concept-Based Certificates for Unseen Compositions", "url": "https://arxiv.org/abs/2611.31627"}]
---
<p lang="zh-CN">Phuc Linh Ngo 等人在一篇预印本中发现，视觉分类器给出的部件属性即使符合类别规则，也可能支持错误的类别。在熟悉部件组成的新组合上，作者观察到，一种联合预测模型误读某个部件时，比随机情况下更容易报出常与其他部件共现的属性。一组看起来彼此吻合的线索，可能来自同一个共现捷径。</p>

<p lang="en">In a preprint, Phuc Linh Ngo and colleagues find that part attributes can satisfy a vision classifier’s category rules and still support the wrong class. On new combinations of familiar parts, one jointly trained model misread parts in ways that favored attributes commonly seen alongside other parts more often than chance would predict. Apparently consistent clues can share the same co-occurrence shortcut.</p>

<p lang="zh-CN">作者的 OCVE 方案为每个部件单独裁图、单独做一次前向推理，并把不可见部件标为不可见。在 FunnyBirds 的未见类别测试中，该方案为 52% 的图像出具了分类证书，论文报告的风险为 0.4%。如果视觉质检要依据部件证据自动放行，可以把未见部件组合单独留作验收集，允许系统弃权，并同时记录出具判定的比例和这些判定中的错误率。</p>

<p lang="en">The authors’ OCVE design runs a separate forward pass on a crop of each part and marks parts that are out of view as unseen. On unseen FunnyBirds classes, it issued classification certificates for 52% of images at a reported risk of 0.4%. A visual inspection team using part evidence for automatic approval can reserve unseen part combinations for acceptance testing, let the system abstain, and track both the share of images it classifies and the error rate among those decisions.</p>
