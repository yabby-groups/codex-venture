---
category: "audio"
summaryEn: "A preprint reports 38.15%–55.00% word error rates on a 57-speaker Nepali-accented English corpus. Its test design offers a way to check how well transcription tools handle the people and vocabulary they’ll encounter."
summaryZh: "预印本报告，开源转写基线在 57 位说话者的尼泊尔口音英语语料上，词错误率为 38.15%–55.00%。语料设计也为上线前用目标用户的声音做验收提供了参考。"
tags: ["speech-recognition", "accent", "evaluation"]
titleEn: "A Nepali-accented English test exposes gaps in speech recognition"
titleZh: "尼泊尔口音英语测试中，开源转写基线的词错误率达 38%–55%"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-30T05:03:08+08:00"
sources: [{"title": "A Nepali-Accented English Evaluation Dataset for Automatic Speech Recognition", "url": "https://arxiv.org/abs/2611.28263"}]
---
<p lang="zh-CN">Santosh Dahal 和 Kiran Chandra Dahal 在 11 月 20 日提交的预印本中报告，开源语音识别基线在他们采集的尼泊尔口音英语语料上，词错误率为 38.15%–55.00%。作者以相应模型卡中 LibriSpeech test-clean 的 2%–4% 作为描述性参照。两组语料的说话人、内容和录音条件存在差异，因此这个比较无法单独量化口音的影响。<a href="https://arxiv.org/abs/2611.28263">论文</a></p>

<p lang="en">In a preprint submitted November 20, Santosh Dahal and Kiran Chandra Dahal report word error rates of 38.15%–55.00% for open-source speech recognition baselines on a Nepali-accented English corpus they collected. For context, the corresponding model cards report 2%–4% on LibriSpeech test-clean. The corpora differ in speakers, content, and recording conditions, so the comparison cannot isolate the effect of accent. <a href="https://arxiv.org/abs/2611.28263">Paper</a></p>

<p lang="zh-CN">语料包含 57 位说话者。每个会话有 22 道提示，覆盖发音、领域词汇和即兴表达，并附有人工录音质量标签。做转写验收时，可以按同样的思路设计样本，把目标用户的常见口音、工作中常说的术语和自然说话片段放进测试，并记录录音质量，方便回查错误出现在哪些条件下。</p>

<p lang="en">The corpus covers 57 speakers. Each session uses 22 prompts spanning pronunciation, domain vocabulary, and spontaneous speech, with recording quality labeled by hand. A transcription acceptance test can borrow that design by sampling the accents, workplace terminology, and spontaneous speech common among its users, and recording audio quality so errors can be traced to the conditions in which they occur.</p>
