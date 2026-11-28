---
category: "image"
summaryEn: "CtrlCT tested whether five public chest CT generators respond to changes in a report. The most credible ones barely reacted to an added pleural effusion."
summaryZh: "CtrlCT 检验了五个公开胸部 CT 生成器能否响应报告编辑。其中整体可信度最高的几款，对新增胸腔积液几乎没有反应。"
tags: ["medical-imaging", "synthetic-data", "ctrlct"]
titleEn: "A realistic-looking chest CT can barely respond to a new finding in the report"
titleZh: "生成的胸部 CT 看起来像真的，改一句报告却可能几乎不变"
editorial: {"score": 80, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T05:15:55+08:00"
sources: [{"title": "One, No One and One Hundred Thousand CTs: Testing Anatomical Control in Text-to-CT Generation", "url": "https://arxiv.org/abs/2611.33003"}]
---
<p lang="zh-CN">在 CtrlCT 预印本比较的五个公开胸部 CT 生成器中，整体可信度最高的几款，对报告里新增的胸腔积液几乎没有反应。对编辑响应最强的生成器，生成结果的逼真度和多样性则较低。作者在 11 月 25 日公布的预印本中报告了这项比较，评估涵盖 940 份胸部 CT，以及 687 次涉及胸腔积液或心脏增大的报告编辑。</p>

<p lang="en">Among five public chest CT generators compared in the CtrlCT preprint, the most credible barely responded when a report was edited to add a pleural effusion. The most responsive generators produced less realistic and less diverse scans. The authors reported the comparison in a preprint announced November 25. It covered 940 chest CTs and 687 report edits involving pleural effusion or cardiac enlargement.</p>

<p lang="zh-CN">如果要用生成器制作带指定病征的训练样本，可以照这个思路加一项验收。固定随机种子，只改报告里的一处描述，检查目标病征有没有按要求变化、报告明确否定的病征是否仍然缺席，并用更换种子时的变化作为参照，检查远处解剖结构有没有被意外带动。换几个种子再做同样的对照，可以看到这种控制是否稳定。论文报告的取舍来自这组胸部 CT 和病征编辑。</p>

<p lang="en">If you are selecting a generator to produce training examples with a specified finding, try the same kind of acceptance test. Hold the seed fixed, change one finding in the report, and check whether the requested finding changes and explicitly negated findings stay absent. Compare changes in distant anatomy with the variation you get from changing the seed alone. Repeat the edit across seeds to see how consistently the generator responds. The reported trade-off comes from this set of chest CTs and finding edits.</p>
