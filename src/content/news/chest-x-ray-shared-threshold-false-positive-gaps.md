---
category: "models"
summaryEn: "A two-hospital preprint analysis finds racial-group gaps in chest X-ray false-positive rates at a shared threshold despite finding no statistically significant AUROC gaps. Deployment reviews can ask for both measures by site and group."
summaryZh: "一项涉及两家医院的预印本分析显示，胸片模型的组间 AUROC 差异未达统计显著，共用阈值下的误报率却出现显著差异。上线评审可按医院和群体同时查看两类指标。"
tags: ["medical-imaging", "model-evaluation", "decision-thresholds"]
titleEn: "At a shared threshold, chest X-ray false-positive gaps surface"
titleZh: "胸片模型共用阈值，两家医院都出现群体误报率差异"
editorial: {"score": 74, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T16:32:12+08:00"
sources: [{"title": "Race and gender differences in medical imaging models arise at the shared decision threshold", "url": "https://arxiv.org/abs/2608.25981"}]
---
<p lang="zh-CN">在两家记录了种族信息的医院，预印本作者评估了 117 个胸片分类模型。两家医院里，各模型的种族组间 AUROC 差异均未达到统计显著。应用各组共用的决策阈值后，两院分别有 107 个和 54 个模型出现统计显著的组间误报率差异。报告的中位差异分别相当于每 100 张不含目标征象的胸片多 12 次和 6 次误报。结果来自 11 月 24 日公告的 arXiv 预印本 v3。 <a href="https://arxiv.org/abs/2608.25981">arXiv 预印本</a></p>

<p lang="en">The authors of a preprint evaluated 117 chest X-ray classifiers at two hospitals that recorded race. At either hospital, none of the models showed a statistically significant difference in AUROC between racial groups. At a decision threshold shared across groups, 107 models at one hospital and 54 at the other showed statistically significant differences in false-positive rates. The reported median gaps were equivalent to 12 and 6 additional false positives per 100 X-rays without the target finding, respectively. The results appear in version 3 of the arXiv preprint, announced on November 24. <a href="https://arxiv.org/abs/2608.25981">arXiv preprint</a></p>

<p lang="zh-CN">AUROC 衡量模型区分有无目标征象的排序能力。医院选定运行阈值后，误报率和敏感度才能描述该运行点的误报与检出情况。上线评审时，可以要求报告按医院和群体列出 AUROC，并在拟用阈值下同时列出误报率和敏感度，再据此判断是否需要补做本地验证。</p>

<p lang="en">AUROC measures how well model scores rank cases with the finding above cases without it. At the hospital’s chosen operating threshold, the false-positive rate and sensitivity describe how often the model raises a false alarm and how often it detects the finding. For deployment review, ask for AUROC by hospital and patient group alongside false-positive rates and sensitivity at the proposed threshold, then use those results to decide whether further local validation is needed.</p>
