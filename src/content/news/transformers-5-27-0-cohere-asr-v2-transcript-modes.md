---
category: "audio"
summaryEn: "Transformers 5.27.0 adds Cohere ASR v2 with verbatim and clean modes, plus word timestamps for finding a line in the original recording."
summaryZh: "Transformers 5.27.0 加入 Cohere ASR v2，同一段录音可按用途生成逐字稿或清理后的稿件，还能按词定位回听。"
tags: ["transformers", "cohere-asr-v2", "speech-recognition"]
titleEn: "Cohere ASR v2 in Transformers offers two transcript modes for quotes and captions"
titleZh: "Cohere ASR v2 登陆 Transformers，找原话和做字幕可以分开选模式"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-08T12:00:25+08:00"
sources: [{"title": "Release v5.27.0", "url": "https://github.com/huggingface/transformers/releases/tag/v5.27.0"}]
---
<p lang="zh-CN">同一段采访既要找原话又要出字幕，可以先按用途选转录模式。12 月 7 日发布的 Transformers v5.27.0 加入了 Cohere ASR v2。核对引文时，可以从逐字稿里找到候选句，按词级时间戳定位到原录音再听一遍。做字幕初稿时，可以先试清理模式，看看输出是否更容易读。</p>

<p lang="en">If an interview needs both quotes and captions, choose the transcript mode for the job. Transformers v5.27.0, released December 7, adds Cohere ASR v2. For a quote, find the line in verbatim mode and use the word timestamps to cue up the original audio for a listen. For a first caption draft, try clean mode and see how the output reads.</p>

<p lang="zh-CN">Hugging Face 的发布说明列出了 4.5 亿和 21.5 亿参数两个版本，支持 14 种语言和长音频分块。说明还列出 10 毫秒或 80 毫秒两档词级时间戳分辨率。引用时仍以回听到的原话为准。<a href="https://github.com/huggingface/transformers/releases/tag/v5.27.0">发布说明</a></p>

<p lang="en">Hugging Face’s release notes list 450-million and 2.15-billion parameter versions, support for 14 languages, and chunking for long recordings. They list word-level timestamps at 10 ms or 80 ms resolution. Use what you hear in the recording as the final check on a quote. <a href="https://github.com/huggingface/transformers/releases/tag/v5.27.0">Release notes</a></p>
