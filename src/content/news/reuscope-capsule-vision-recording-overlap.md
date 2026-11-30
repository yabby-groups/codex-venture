---
category: "models"
summaryEn: "An audit found 41 source recordings on both sides of a capsule endoscopy benchmark split. Removing that training source lowered the overall validation score but raised it on the other sources."
summaryZh: "审计发现，胶囊内镜基准的训练和验证集共享 41 段源录像。移除相应训练来源后，公开验证总分下降，其他来源子集的分数却上升。"
tags: ["dataset-auditing", "medical-imaging", "evaluation"]
titleEn: "A capsule endoscopy benchmark shared 41 recordings across training and validation"
titleZh: "胶囊内镜基准的训练和验证集共享了 41 段源录像"
editorial: {"score": 82, "tier": "standard", "audience": "adjacent"}
published: "2026-11-30T12:46:20+08:00"
sources: [{"title": "ReuScope: Auditing Data Reuse and Evaluation Sensitivity in Capsule Vision 2024", "url": "https://arxiv.org/abs/2610.41835"}]
---
<p lang="zh-CN">Capsule Vision 2024 的公开训练集和验证集里，有内容逐字节相同的文件。Eunseob Choi 等人用 ReuScope 核查还发现，为数据集提供帧的 41 段 Kvasir-Capsule 录像全部跨越两边。作者能确认来源录像重叠，但由于缺少可跨录像关联的患者标识，无法确定涉及多少名共同患者。<a href="https://arxiv.org/abs/2610.41835">arXiv 预印本</a></p>

<p lang="en">The public training and validation splits of Capsule Vision 2024 contain byte-identical files. In their ReuScope audit, Eunseob Choi and colleagues also found that all 41 Kvasir-Capsule recordings that contributed frames appeared in both splits. The authors could establish overlap at the recording level. They lacked cross-recording patient identifiers to count how many patients the splits shared. <a href="https://arxiv.org/abs/2610.41835">arXiv preprint</a></p>

<p lang="zh-CN">在 11 月 22 日修订的 v2 中，作者报告了十组配对随机种子的结果。移除所有归于 Kvasir-Capsule 的训练条目以及其他来源中五条近匹配记录后，公开验证集的平衡准确率从 82.5% 降到 61.2%。用同一批训练好的模型，只看其他来源的验证样本，移除数据后反而提高了 1.38 个百分点。分差衡量的是评估对移除训练来源的敏感性，单凭它无法算出数据泄漏抬高了多少分。做按帧采样的视频评测时，可以先按原始录像检查分区，再按来源分别报告分数。</p>

<p lang="en">In v2, revised November 22, the authors report results from ten paired seeds. Removing all training rows attributed to Kvasir-Capsule and five near-matches from other sources dropped public-validation balanced accuracy from 82.5% to 61.2%. Evaluating the same fitted models on validation rows from the other sources alone flipped the result: removal improved balanced accuracy by 1.38 percentage points. The score difference measures sensitivity to removing a training source. Quantifying any inflation from leakage would require further evidence. For video evaluations built from sampled frames, audit the splits by original recording and report scores by source.</p>
