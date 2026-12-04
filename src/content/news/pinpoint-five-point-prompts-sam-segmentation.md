---
category: "models"
summaryEn: "With the same boxes and five-point budget, PinPoint improved mask overlap across RefCOCO splits. The result gives teams a way to test whether their point selector is contributing to mask spillover."
summaryZh: "固定定位框和五点预算后，PinPoint 在 RefCOCO 各划分上提高了掩膜重合度。若掩膜吃进背景，可以先做一次只换选点策略的对照。"
tags: ["pinpoint", "sam", "image-segmentation", "refcoco"]
titleEn: "When a SAM mask spills past the target, try changing its five prompt points"
titleZh: "SAM 把旁边的物体也抠进去了？先试着换掉五个提示点"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-04T22:00:15+08:00"
sources: [{"title": "Points That Matter: Informative Point Selection for Training-Free Referring Segmentation", "url": "https://machinelearning.apple.com/research/informative-point-selection"}]
---
<p lang="zh-CN">定位框已经圈住目标，SAM 却把旁边的物体也抠了进来。PinPoint 的实验把注意力放在送给分割模型的五个提示点上。Pouya Sadeghi、Shawn (Data) He 等六位作者先用四种经典视觉线索在框内挑选位置分散的点，再让参数固定的视觉语言模型判断每个点属于目标还是背景，筛掉低置信度标签后交给 SAM。</p>

<p lang="en">The box contains the right object, but the SAM mask spills onto its neighbor. PinPoint tests what happens when you change the five points sent to the segmenter. Pouya Sadeghi, Shawn (Data) He, and four coauthors used four classical visual cues to pick spatially dispersed points inside the box. A frozen vision-language model checked whether each point indicated the target or background, and low-confidence labels were filtered out before prompting SAM.</p>

<p lang="zh-CN">作者把定位框、验证器、过滤器和分割器都固定在同一设置下，并对照相同的五点预算。在 RefCOCO 的各个划分上，PinPoint 的累计交并比（cIoU，衡量预测掩膜与标注的重合程度）比对照中最强的非均匀选点方法高 5.2 至 10.1 个点。在 gRefCOCO 上，改进出现在已经返回定位框的样本中，无目标判断的准确率与对照持平。排查时可以分开看这两种情况：框大致正确但掩膜外溢，可以固定框试换选点策略。图中压根没有目标，则应单独检查系统判定无目标的环节。</p>

<p lang="en">The authors held the boxes, verifier, filter, and segmenter fixed and gave each method the same five-point budget. Across RefCOCO splits, PinPoint improved cumulative intersection over union, a measure of mask overlap with the ground truth, by 5.2 to 10.1 points over the strongest non-uniform heuristic in the comparison. On gRefCOCO, masks improved for cases with returned boxes, while no-target accuracy was the same as in the comparison. If the box is roughly right but the mask spills over, keep the box fixed and test a different point selector. For images with no target, evaluate the system’s no-target decision separately.</p>
