---
category: "models"
summaryEn: "A patient-disjoint CT angiography audit found corrupt training patches and tested their removal. The AUC estimate fell slightly, with a confidence interval that included zero."
summaryZh: "一项按患者隔离的 CT 血管造影审计确认了异常训练样本，并单独检验剔除效果。重训后的 AUC 点估计略降，置信区间包含零。"
tags: ["medical-imaging", "data-curation", "model-evaluation"]
titleEn: "An imaging audit removed 170 blank training patches and found no AUC gain"
titleZh: "医疗影像审计删掉 170 个全零训练样本，未观察到 AUC 提升"
editorial: {"score": 79, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T23:01:58+08:00"
sources: [{"title": "Leakage-Safe Auditing of Attribution-Driven Data Curation in Medical Imaging", "url": "https://arxiv.org/abs/2611.31096"}]
---
<p lang="zh-CN">一项针对 CT 血管造影动脉瘤候选区域分类器的审计，在训练集中找到了 170 个数组值全为零的正样本。作者按患者隔离数据，并用五组配对随机种子比较重训结果。删除这些样本后，AUC 从 0.9652 降到 0.9617，差值为 −0.0035，95% 置信区间为 −0.0082 至 0.0007。点估计下降，区间仍包含零。</p>

<p lang="en">An audit of a classifier for aneurysm candidates in CT angiography found 170 positive training patches whose arrays contained only zeros. The authors kept patients separate across data splits and compared retraining runs across five paired random seeds. After removal, AUC went from 0.9652 to 0.9617, a difference of −0.0035 with a 95% confidence interval of −0.0082 to 0.0007. The point estimate fell, and the interval included zero.</p>

<p lang="zh-CN">这次审计还推翻了一个包含 321 个图像块的旧注意力异常分组。旧记录缺少样本标识符，研究人员当时按位置把记录与文件配对。对要签字批准数据清洗的团队，这项研究给出了两道可复核的关口。先用稳定 ID 确认异常确实对应到这些样本，再用患者隔离的评估和等量随机删除对照，检验剔除是否改善指标。<a href="https://arxiv.org/abs/2611.31096">arXiv 预印本</a></p>

<p lang="en">The audit also invalidated an earlier group of 321 patches flagged for attention failures. The old records lacked sample identifiers, so they had been matched to files by position. That gives teams signing off on data cleanup two checks they can reproduce. First, use stable IDs to confirm which samples have the anomaly. Then test whether removal improves the metric using patient-disjoint evaluation and a control that removes the same number of randomly selected samples. <a href="https://arxiv.org/abs/2611.31096">arXiv preprint</a></p>
