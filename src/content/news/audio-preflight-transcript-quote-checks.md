---
category: "audio"
summaryEn: "Screen recordings for missing speech and severe clipping before upload. Before saving model output, check that every item is present and every quoted passage appears in the transcript."
summaryZh: "上传前筛出无有效语音或严重削波的录音。写入模型结果前，核对项目是否齐全、引用能否在转写稿中找到。"
tags: ["audio-preflight", "speech-to-text", "llm-validation"]
titleEn: "The AI scored a silent recording. What should the pipeline check?"
titleZh: "全静音录音也被 AI 打了分，在哪两步拦下来？"
type: "workflows"
version: "适用于批量音频转写与 LLM 评估 / batch audio transcription and LLM evaluation"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-11T08:00:41+08:00"
sources: [{"title": "打造可阻擋不存在原文引述的 AWS 口試自動閱卷管線：結合確定性音訊預檢、VAD 靜音裁切與 Amazon Transcribe", "url": "https://dev.to/dan_ccc/da-zao-ke-zu-dang-bu-cun-zai-yuan-wen-yin-shu-de-aws-kou-shi-zi-dong-yue-juan-guan-xian-jie-he-que-ding-xing-yin-xun-yu-jian-vad-jing-yin-cai-qie-yu-amazon-transcribe-1hig"}]
---
<p lang="zh-CN">一段几乎只有底噪的口试录音照样走完了云端转写和评分流程。Danny C. 在 DEV 上写道，模型编了一段逐字稿里没有的引文，还给出了分数。同一批录音中，严重削波让另一份转写变得支离破碎，部分评分结果还漏掉了第二题。<a href="https://dev.to/dan_ccc/da-zao-ke-zu-dang-bu-cun-zai-yuan-wen-yin-shu-de-aws-kou-shi-zi-dong-yue-juan-guan-xian-jie-he-que-ding-xing-yin-xun-yu-jian-vad-jing-yin-cai-qie-yu-amazon-transcribe-1hig">原文</a></p>

<p lang="en">An oral-exam recording with little more than background noise made it through cloud transcription and grading. Danny C. wrote on DEV that the model invented a quote absent from the transcript and assigned a score. In the same batch, severe clipping mangled another transcript, and some grading responses skipped the second question. <a href="https://dev.to/dan_ccc/da-zao-ke-zu-dang-bu-cun-zai-yuan-wen-yin-shu-de-aws-kou-shi-zi-dong-yue-juan-guan-xian-jie-he-que-ding-xing-yin-xun-yu-jian-vad-jing-yin-cai-qie-yu-amazon-transcribe-1hig">Original account</a></p>

<p lang="zh-CN">在上传前做本地预检。用语音活动检测（VAD）找可能有人说话的片段，同时检查录音是否严重削波，也就是波形峰值是否被截平。没有检测到有效语音或削波严重时，暂停上传并保留原音供人工复核。Danny C. 报告，两份人为加入的异常样本都在上传 S3 前被拦下。背景噪声接近说话声时，先对照原音和裁剪片段抽听，再决定是否采用裁剪结果。作者的低信噪比测试中出现了字首被截掉的情况。</p>

<p lang="en">Check files locally before uploading them. Use voice activity detection (VAD) to flag sections likely to contain speech, and check for severe clipping, where the waveform peaks are cut flat. If the check detects no usable speech or finds severe clipping, pause the upload and save the original for manual review. Danny C. reports that both deliberately faulty samples were stopped before upload to S3. When background noise is close to the speech level, listen to a few original and trimmed segments before deciding whether to use the trimmed audio. In the author’s low signal-to-noise test, trimming cut off the starts of words.</p>

<p lang="zh-CN">要求模型为每个预期项目返回项目 ID、结果和逐字引文。只有每个预期 ID 都恰好出现一次、每条引文都非空且能在送给模型的同一份转写稿中逐字找到，整份结果才能进入下一步。任一条件不满足，就把整份结果转人工复核。引文是否足以支撑对应结果，由人工判断。转写有疑问时，复核人员回听原音。有总分的任务在逐项核验通过后按评分规则重算总分。</p>

<p lang="en">Require the model to return an item ID, a result, and a verbatim quote for each expected item. The response can proceed only if every expected ID appears exactly once and every quote is nonempty and matches a passage word for word in the same transcript the model received. If any condition fails, send the entire response for manual review. A human reviewer decides whether each quote supports the corresponding result and checks the original recording if the transcript is in doubt. For tasks that produce a total score, recalculate it from the validated items using the scoring rules.</p>
