---
category: "open-source"
summaryEn: "Clef-omni accepts MP4 and WebM clips. A small set of hand-labeled examples can help you decide whether sending whole clips is enough to route them for human review or whether to add transcripts or key frames."
summaryZh: "Clef-omni 接受 MP4 和 WebM。用一小批人工标注的片段，可以检验整段视频输入能否满足送审规则，以及哪些漏判值得补转写或关键帧。"
tags: ["clef-omni", "multimodal", "video-triage"]
titleEn: "Can Clef-omni route short clips for review from the whole video?"
titleZh: "把整段短视频交给 Clef-omni，能判断哪些要送审吗？"
type: "workflows"
version: "Clef-omni (2026-10-09 announcement)"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-11-29T04:01:19+08:00"
sources: [{"title": "Introducing Clef-omni with full multimodality, plus a faster Clef and a cheaper Clef-flash", "url": "https://blog.cloudflare.com/clef-faster-cheaper-multimodal"}]
---
<p lang="zh-CN">如果一条短视频要结合口播和画面才能决定是否送人工复核，可以先用原视频做分流原型。Michelle Chen、Alex Reneau 和 Kevin Jain 在 Cloudflare 2026 年 10 月 9 日的发布文中写道，早期 Clef 支持图像和视频帧数组，Clef-omni 则接受 MP4 和 WebM 视频，也支持 WAV、MP3 音频以及文本和图像。整段视频可以作为原型的起点，抽帧和转写可以等看过结果再决定是否加入。<a href="https://blog.cloudflare.com/clef-faster-cheaper-multimodal">Cloudflare 发布原文</a></p>

<p lang="en">If routing a short clip to human review depends on both what’s said and what’s shown, start the prototype with the original video. In Cloudflare’s October 9, 2026 announcement, Michelle Chen, Alex Reneau, and Kevin Jain wrote that the earlier Clef supported images and arrays of video frames. Clef-omni accepts MP4 and WebM video, along with WAV and MP3 audio, text, and images. Starting with the whole clip lets you decide whether to add frame extraction or transcription after looking at the results. <a href="https://blog.cloudflare.com/clef-faster-cheaper-multimodal">Cloudflare’s announcement</a></p>

<p lang="zh-CN">从一条具体规则开始。假设素材库规定，口播承诺「免费试用」，但画面小字提示「到期自动续费」的视频要送审。准备几段 MP4 或 WebM，把同时出现两种线索、只出现一种线索和都没有的样本混在一起，再由人工按这条规则标好预期去向。用同一条规则逐段测试，请模型给出「送审」或「放行」，并说明听到和看到的依据。</p>

<p lang="en">Start with one rule. Suppose your media library sends clips for review when the narration promises a free trial and the on-screen fine print says it renews automatically. Prepare a few MP4 or WebM clips with both cues, just one cue, or neither, and label the expected routing decision by hand. Apply the same rule to each clip and ask the model to return “review” or “pass” with the evidence it heard and saw.</p>

<p lang="zh-CN">对照人工标签时，先看该送审却被放行的片段，再回看模型漏掉的是口播还是画面。如果反复漏掉口播，可以对同一批片段试加转写。如果常错过一闪而过的小字，可以试补关键帧，再看同一类漏判是否减少。这是依据 Cloudflare 发布资料设计的评估流程，编辑部未运行模型。发布文确认了输入格式，分流效果需要用自己的样本验证。</p>

<p lang="en">When checking against the human labels, start with clips that should have gone to review and see whether the model missed the spoken or visual cue. If it repeatedly misses the narration, try adding transcripts for the same clips. If it often misses fine print that flashes briefly on screen, try adding key frames and check whether that kind of miss becomes less frequent. This evaluation workflow is based on Cloudflare’s announcement. We did not run the model. The announcement establishes which input formats are supported, and routing performance needs to be checked on your own clips.</p>
