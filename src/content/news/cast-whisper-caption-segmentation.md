---
category: "audio"
summaryEn: "A production television captioning pipeline gives rejected audio a second look. Its evaluation offers Whisper users two places to check for missing dialogue, invented words, and repetition."
summaryZh: "已投入电视字幕生产的 CAST 会复查切分时丢弃的音频。用 Whisper 排查漏词、凭空转写和重复时，可以从切分结果的两端入手。"
tags: ["whisper", "captions", "voice-activity-detection"]
titleEn: "How CAST gives quiet dialogue a second chance in Whisper captions"
titleZh: "Whisper 漏掉轻声对白时，CAST 会复查被切掉的音频"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-11-29T23:45:47+08:00"
sources: [{"title": "CAST: A Deployed Speech-to-Text Cascade for Closed Captioning of Entertainment Television", "url": "https://arxiv.org/abs/2611.31055"}]
---
<p lang="zh-CN">电视字幕系统 CAST 会复查第一轮语音活动检测丢弃的片段，根据语义和声学信号判断是否保留。一轮切分可能漏掉轻声对白，也可能把近乎静音的片段送给 Whisper，触发凭空转写或重复。排查长节目字幕时，可以回听被丢弃的低能量片段找漏词，再抽查保留下来的近静音片段，看看字幕里是否出现原声中没有的词或重复文本。</p>

<p lang="en">CAST, a television captioning system, revisits segments discarded by its first voice activity detection pass and uses semantic and acoustic checks to decide whether to keep them. A single pass can miss quiet dialogue while sending nearly silent clips to Whisper, where they can yield invented or repeated words. When debugging long-form captions, listen to a sample of discarded low-energy clips for missing speech, then check retained near-silence for invented or repeated text.</p>

<p lang="zh-CN">据 11 月 24 日列入 arXiv 的预印本，CAST 于 2026 年 8 月下旬进入作者团队的电视字幕生产流程，承担语音转文本环节。系统在单张 NVIDIA L4 上运行，使用冻结的 Whisper large-v3，并加入语言识别、歌词路由和针对可疑转写的检测与修复。在作者评估的 100 份内部素材、共 60.46 小时上，整套 CAST 流水线的归一化词错误率为 5.36%，WhisperX 流水线为 6.99%。这个对比衡量的是整套系统的表现。</p>

<p lang="en">According to the preprint listed on arXiv on November 24, CAST entered the authors' production television captioning workflow in late August 2026 as its speech-to-text stage. It runs on a single NVIDIA L4 with a frozen Whisper large-v3 model and adds language identification, lyrics routing, and detection and repair of suspect transcripts. On 100 in-house assets totaling 60.46 hours, the authors report a normalized word error rate of 5.36% for the full CAST pipeline and 6.99% for the WhisperX pipeline. The comparison measures the pipelines as a whole.</p>
