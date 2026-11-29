---
category: "image"
summaryEn: "LexiDet-OVD measured how much detection accuracy varied across equivalent prompts. The results suggest testing the weakest wording users are likely to try."
summaryZh: "LexiDet-OVD 量化了等义提示之间的检测精度差距。上线前，可以用固定的一批图找出哪些常用叫法更容易漏检。"
tags: ["lexidet-ovd", "object-detection", "prompt-sensitivity"]
titleEn: "Equivalent prompts can move a detector’s AP50 by nearly 30 points"
titleZh: "给同一目标换个叫法，检测器 AP50 最多相差近 30 点"
editorial: {"score": 75, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T17:32:10+08:00"
sources: [{"title": "LexiDet-OVD: Benchmarking Lexical Sensitivity in Open-Vocabulary Object Detection", "url": "https://arxiv.org/abs/2611.29851"}]
---
<p lang="zh-CN">给同一个检测目标换一种叫法，开放词汇检测器的 AP50 在一组样本上最多相差 29.9 点。2026 年 11 月 24 日公告的 LexiDet-OVD 预印本在固定的 COCO 和 LVIS 样本上评估了四个检测器家族。作者报告，等义提示中，表现最好和最差的提示在 COCO 上相差 5.3–23.4 点，在 LVIS 上相差 5.1–29.9 点。</p>

<p lang="en">Changing the wording for the same target shifted an open-vocabulary detector’s AP50 by as much as 29.9 points on one image set. The LexiDet-OVD preprint, announced on November 24, 2026, evaluated four detector families on fixed samples from COCO and LVIS. The authors report best-to-worst AP50 gaps among equivalent prompts of 5.3 to 23.4 points on COCO and 5.1 to 29.9 points on LVIS.</p>

<p lang="zh-CN">维护图片检索或自动标注工具时，可以固定一批图片，分别用几种用户常用的等义叫法跑检测，检查表现最差的叫法漏掉了哪些目标。论文报告，合并多条提示的检测结果在部分设置中有收益，效果取决于检测器和数据集。是否在自己的工具里做合并，可以用同一批图复查。</p>

<p lang="en">If you maintain an image search or tagging tool, try several equivalent phrases your users actually use on the same batch of images. Inspect what the weakest phrase misses. The paper reports that combining detections from multiple prompts helped in some settings, with results depending on the detector and dataset. You can use the same images to check whether combining prompts helps your tool.</p>
