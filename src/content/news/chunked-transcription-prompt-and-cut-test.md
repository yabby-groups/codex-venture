---
category: "audio"
summaryEn: "Rerun a short excerpt with and without the previous transcript as a prompt, then listen across the original cut to find where the words went missing."
summaryZh: "用同一小段录音对照有无上一段文本提示，再回听原切点两侧，判断该改提示还是移动切点。"
tags: ["transcription", "whisper", "voxprep"]
titleEn: "Missing sentences in chunked transcription? Test the previous-chunk prompt"
titleZh: "长录音切片转写漏句，先关掉上一段文本提示做对照"
type: "comparisons"
version: "2026-12-06 author report on chunked transcription"
verified: "2026-12-07"
status: "current"
tested: false
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-12-07T16:04:20+08:00"
sources: [{"title": "Why chunked transcription drops sentences: tests on 70+ recordings", "url": "https://dev.to/ll333111/why-chunked-transcription-drops-sentences-tests-on-70-recordings-55gg"}]
---
<p lang="zh-CN">同一段 20 分钟的英文录音，切片转写时把上一段的转写文本作为提示传入，漏了两句，词错误率为 7.5%。去掉提示后，没有漏句，词错误率降到 5.5%。这是 voxprep 作者 Lucas Liu 在 12 月 6 日发表的测试记录中的一个样本。作者报告测试了 70 多份录音，这两个数字对应的是这一段英文录音。<a href="https://dev.to/ll333111/why-chunked-transcription-drops-sentences-tests-on-70-recordings-55gg">作者的测试记录</a></p>

<p lang="en">On one 20-minute English recording, chunked transcription dropped two sentences when the previous chunk’s transcript was passed in as a prompt. The word error rate was 7.5%. With the prompt removed, no sentences were dropped and the error rate fell to 5.5%. Voxprep author Lucas Liu reported testing more than 70 recordings in his December 6 write-up. Those figures are for that one English sample. <a href="https://dev.to/ll333111/why-chunked-transcription-drops-sentences-tests-on-70-recordings-55gg">Liu’s test write-up</a></p>

<p lang="zh-CN">挑一段已经出现漏句的录音，保留原来的切点、模型和其他设置，只重跑出问题的切片及相邻片段。做两次转写，一次照常传入上一段文本，一次清空提示。对着原音核对同一句话在两份结果里是否完整。如果团队用逐字稿统计错误，可以同时记下漏句数和词错误率，方便区分整句缺失与零散错词。</p>

<p lang="en">Pick a recording with a known omission. Keep the original cut points, model, and other settings, then rerun the affected chunk and its neighbors. Transcribe them once with the previous chunk’s text as a prompt and once with the prompt blank. Listen to the source and check whether the same sentence is complete in both outputs. If you score against a reference transcript, record the number of missing sentences alongside word error rate so you can distinguish whole-sentence omissions from scattered word errors.</p>

<p lang="zh-CN">如果两次都在切点附近出错，回听切点两侧。如果一个词被切成两半，把切点移到附近的停顿，再用相同的提示设置重跑。Liu 介绍的 voxprep 用 Silero 检测语音停顿，连续讲话时则寻找较安静的位置。先在小段录音上分开检查提示和切点，再决定整场录音值得改哪项设置。</p>

<p lang="en">If both runs fail near a cut, listen on either side of it. If the cut splits a word, move it to a nearby pause and rerun with the same prompt settings. Liu describes using Silero in voxprep to find pauses in speech and looking for a quieter point when speech is continuous. Test the prompt and the cut separately on a short excerpt before deciding what to change for the whole recording.</p>
