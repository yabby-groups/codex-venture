---
category: "models"
summaryEn: "Controlled named-entity errors in reference translations reversed up to eight of 36 pairwise rankings in the REBEAL study, giving teams a concrete check before acting on close scores."
summaryZh: "REBEAL 在参考译文中引入命名实体错误，最多使 36 组排名比较中的 8 组翻转。凭微弱分差选型前，值得先抽查专名。"
tags: ["machine-translation", "evaluation", "benchmarks"]
titleEn: "Wrong names in reference translations can flip system rankings"
titleZh: "参考译文写错专名，翻译系统的排名也可能翻转"
editorial: {"score": 79, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T06:45:16+08:00"
sources: [{"title": "REBEAL: Human References Are No Longer the Best Translation, and Metrics Do Not Notice", "url": "https://arxiv.org/abs/2611.32623"}]
---
<p lang="zh-CN">参考译文里的专名出了错，两个翻译系统的相对名次也可能跟着变。REBEAL 的作者在三个语言对上测试了八种自动指标，在参考译文中人为引入七类错误。论文报告，八种指标都未识别出实验中的命名实体错误。在九个系统的 36 组两两比较中，这类错误最多使 8 组的相对次序翻转。</p>

<p lang="en">An error in a proper name in the reference translation can change which of two translation systems ranks higher. The REBEAL authors tested eight automatic metrics across three language pairs, introducing seven types of errors into the references under controlled conditions. The paper reports that all eight metrics missed the named-entity errors in the experiment. Those errors reversed up to eight of the 36 pairwise rankings among nine systems.</p>

<p lang="zh-CN">如果两个候选系统的自动评分接近，选型前可以先抽查参考译文里的人名、地名和机构名，回到原文逐一确认。发现问题后，可以修正参考译文重算分数，并单独比较两个系统在涉及这些实体的句子上译得怎样。</p>

<p lang="en">If two candidates have close automatic scores, check a sample of people, place, and organization names in the references against the source text. If you find errors, correct the references and rerun the scoring. You can also compare how the two systems translate the sentences that contain those entities.</p>
