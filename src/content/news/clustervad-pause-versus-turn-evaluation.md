---
category: "audio"
summaryEn: "The authors report their lowest voice activity detection error against pause-level labels and competitive results against turn-level labels. That distinction gives transcription teams a concrete way to choose a segmentation test."
summaryZh: "作者报告，ClusterVAD 按停顿标注评估时检测误差最低，按发言轮次标注评估时表现有竞争力。转录团队可以据此选择更贴合产品需求的切段测试。"
tags: ["voice-activity-detection", "transcription", "evaluation"]
titleEn: "ClusterVAD tests speech segmentation at pauses and across speaker turns"
titleZh: "ClusterVAD 用两套标注评估切段：按停顿切，还是按发言轮次切？"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-29T11:45:43+08:00"
sources: [{"title": "ClusterVAD: Threshold-Free Unsupervised Voice Activity Detection with Pre-Trained Neural Representations", "url": "https://arxiv.org/abs/2611.33059"}]
---
<p lang="zh-CN">ClusterVAD 的作者用两种标注口径评估同一个语音活动检测器。按停顿标注评分时，它在论文对比中取得最低检测误差。按说话人轮次标注评分时，作者报告其表现有竞争力。对会议转录和播客字幕来说，同一处句内停顿是否应该成为切段边界，取决于下游希望保留怎样的发言单位。</p>

<p lang="en">The ClusterVAD authors scored the same voice activity detector against two kinds of annotation. It had the lowest detection error in the paper’s comparisons using pause-level labels. The authors report competitive results using speaker-turn labels. For meeting transcripts and podcast captions, whether a pause within a sentence should become a segment boundary depends on what the downstream system treats as a unit of speech.</p>

<p lang="zh-CN">这篇预印本用少量未转录语音对冻结的语音模型表征做聚类，再借助响音度这一声学指标给各簇分配语音或非语音标签。检测时，系统为每段录音拟合一个二状态隐马尔可夫模型，自动判定语音边界，省去手设判定阈值。给现有流程选型时，可以先用符合产品需求的停顿或轮次标注比较切段，再单独检查转录和字幕成品。摘要报告的是检测误差。</p>

<p lang="en">In the preprint, the authors cluster representations from a frozen speech model using a small set of untranscribed audio. They use sonority, an acoustic measure, to label the clusters as speech or non-speech. At inference, a two-state hidden Markov model fitted to each recording determines speech boundaries without a manually set decision threshold. When choosing a detector, compare segmentation against the pause or turn annotations that match your product, then evaluate the resulting transcripts or captions separately. The abstract reports detection error.</p>
