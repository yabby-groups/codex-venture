---
category: "video"
summaryEn: "The wrong test examples can favor the wrong video verifier. A preprint shows why caption and video QA teams should test wrong details and wrong intermediate states separately."
summaryZh: "错例的构造会改变视频裁判的选型结果。一篇预印本指出，字幕和视频问答团队有必要分开测试细节错误和中间状态错误。"
tags: ["video-verification", "evaluation", "video-qa"]
titleEn: "A video verifier can catch a missing event and still miss a wrong detail"
titleZh: "视频裁判能抓住事件有无，却可能漏掉错写的细节"
editorial: {"score": 80, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T21:16:02+08:00"
sources: [{"title": "When Video Verifier Scores Mislead: Capability Assessment and Verifier Selection", "url": "https://arxiv.org/abs/2611.28287"}]
---
<p lang="zh-CN">一个视频裁判能识别明显错误的起始状态，但当错误答案的起点和终点都正确、只有中间状态出错时，论文所测模型在直接判分下的准确率跌到接近随机。Charles Weng 和 Zixi Huang 在 11 月 20 日提交的预印本还发现，用否认事件发生的错例选裁判，会让选型偏离另一类常见错误：事件确实发生，但答案说错了其中一个细节。</p>

<p lang="en">A video verifier can spot an obviously wrong starting state. But when a wrong answer got both endpoints right and misstated only an intermediate state, the tested models fell to near-chance accuracy under direct scoring. In a preprint submitted on November 20, Charles Weng and Zixi Huang also found that selecting a verifier with examples that deny an event occurred can lead to a worse choice for a common error where the event did occur but the answer gets a detail wrong.</p>

<p lang="zh-CN">让模型先写出推理，在每个事件都清楚呈现的受控测试中帮助了四个模型中的三个。在经过人工核验的自然视频上，模型得先找出事件，同一改动在各模型共用的评测流程中没有带来显著提升。给字幕或视频问答流水线选裁判时，可以从实际输出中抽取错例，分别测事件有无、细节错误，以及起止相同但过程不同的情况，再按自家最常遇到的错误选型。</p>

<p lang="en">Having models write out their reasoning first helped three of four models on a controlled test where every event was clearly visible. On human-validated natural videos, where models first had to find the event, the same change produced no significant gain under a shared evaluation protocol. When choosing a verifier for captions or video question answering, sample real outputs and score three error types separately. Check whether the event happened, whether its details are right, and whether the sequence is right when both endpoints match. Then choose based on the errors your pipeline makes most often.</p>
