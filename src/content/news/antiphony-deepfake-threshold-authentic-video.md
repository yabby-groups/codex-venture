---
category: "video"
summaryEn: "Antiphony uses authentic footage to calibrate a deepfake detector’s cutoff. Its false-alarm guarantee applies to the detector fusion stage under specific assumptions about how scores are set and authentic clips are sampled."
summaryZh: "Antiphony 用真视频校准深伪检测阈值。论文给出的误报保证适用于检测分数融合阶段，并对评分流程和真实样本的选取有明确条件。"
tags: ["deepfake-detection", "calibration", "video-moderation"]
titleEn: "Antiphony sets a deepfake detection threshold using authentic video"
titleZh: "Antiphony 用真视频给深伪检测器定阈值"
editorial: {"score": 71, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T17:46:02+08:00"
sources: [{"title": "Antiphony: A Dual-Process Agent for Deepfake Video Detection with Real-Video Calibration", "url": "https://arxiv.org/abs/2611.29999"}]
---
<p lang="zh-CN">Antiphony 预印本提出用一批真实视频来设定深伪检测阈值。系统先合并四个视觉检测模块的分数，再以真实视频的融合分数定阈值。即使团队手头还没有某个新生成器的伪造样本，也可以完成这一步校准。</p>

<p lang="en">The Antiphony preprint proposes setting a deepfake detection threshold using a batch of authentic videos. The system combines scores from four visual detectors and uses the resulting scores on authentic footage to set the cutoff. Teams can carry out that calibration before they have any fakes from a new generator.</p>

<p lang="zh-CN">作者给出的有限样本误报保证适用于四个模块的分数融合阶段，前提是评分流程独立于校准数据确定，而且校准集里的真实样本与待测真实样本可交换。完整系统还会让多模态 Agent 复查阈值附近的视频，并提供额外分数。<a href="https://arxiv.org/abs/2611.29999">arXiv 预印本</a></p>

<p lang="en">The authors’ finite-sample false-alarm guarantee applies to the four-detector fusion stage. It requires the scoring procedure to be fixed independently of the calibration data and the authentic calibration and test samples to be exchangeable. The full system also has a multimodal agent review clips near the cutoff and contribute an additional score. <a href="https://arxiv.org/abs/2611.29999">arXiv preprint</a></p>

<p lang="zh-CN">对视频审核团队来说，可以单独留出一批来自日常上传渠道的真实素材来校准。引入新拍摄设备或更换转码流程后，再用新来源的真实片段复核旧阈值的误报表现。</p>

<p lang="en">A video moderation team could set aside authentic clips from its regular upload channels for calibration. If the team introduces new capture devices or changes its transcoding pipeline, it can use authentic clips from that new source to check how often the old cutoff raises false alarms.</p>
