---
category: "audio"
summaryEn: "In Denis Domino's December benchmark, the priciest clean-speech entry had the highest word error rate. Use the same files, references, and cost calculation to compare services on the recordings you actually handle."
summaryZh: "Denis Domino 的 12 月对照测试里，干净语音表中每小时成本最高的一项，词错误率也最高。选服务时，可以用自己的难听片段、同一份人工参考稿和实付成本重做对照。"
tags: ["speech-to-text", "benchmarks", "word-error-rate"]
titleEn: "Choosing a transcription service? Start with your hardest recording"
titleZh: "选转写服务，先拿一段最难听清的录音去比"
type: "comparisons"
version: "Benchmark run 2026-12-07, source checked 2026-12-10"
verified: "2026-12-10"
status: "current"
tested: false
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-12-10T16:06:06+08:00"
sources: [{"title": "I tested 14 speech-to-text models on the same 4 hours of audio (open data)", "url": "https://dev.to/denis_domino_39c139e9375b/i-tested-14-speech-to-text-models-on-the-same-4-hours-of-audio-open-data-2829"}]
---
<p lang="zh-CN">同一批干净语音里，按 Denis Domino 报告的每小时成本计算，表中最贵的 <code>whisper-1</code> 也录得最高的词错误率。它每音频小时约 0.36 美元，词错误率为 10.9%。同一张表里，<code>gpt-4o-mini-transcribe</code> 这轮实付折合约 0.11 美元，词错误率为 5.5%。词错误率按参考稿的词数计算替换、漏词和多出的词所占的比例。</p>

<p lang="en">On the same clean recordings, <code>whisper-1</code> had both the highest reported cost per audio hour and the highest word error rate in Denis Domino's table. It came in at about $0.36 per audio hour and 10.9% word error rate. In the same table, <code>gpt-4o-mini-transcribe</code> came in at about $0.11 per audio hour based on what the run cost, with a 5.5% error rate. Word error rate counts substitutions, omissions, and extra words relative to the number of words in the reference transcript.</p>

<p lang="zh-CN">这组数据来自 Domino 在 2026 年 12 月 7 日运行的对照。他用同样的 37 个文件测试各服务，总计约 4.1 小时，覆盖 10 种语言。素材包含 23 段独立录音和 14 个加入背景人声或经过模拟电话编码的衍生版本。每份文件按原长提交，不给提示词或语言提示，每个文件在每个模型上只跑一次。干净语音表只汇总各模型共同支持的八种语言，作者也将自家服务 Mictoo 列入比较。作者认为约一个百分点以内的差距可能落在测试噪声里。<a href="https://dev.to/denis_domino_39c139e9375b/i-tested-14-speech-to-text-models-on-the-same-4-hours-of-audio-open-data-2829">Denis Domino 的测试记录</a></p>

<p lang="en">Domino ran the comparison on December 7, 2026, using the same 37 files across services. The roughly 4.1 hours spanned 10 languages, with 23 distinct recordings and 14 variants with background voices or a simulated phone codec. He submitted each full file once per model, without a prompt or language hint. The clean-speech table covers the eight languages common to the models, and Domino included his own service, Mictoo. He treats gaps of roughly one percentage point or less as potentially within the noise. <a href="https://dev.to/denis_domino_39c139e9375b/i-tested-14-speech-to-text-models-on-the-same-4-hours-of-audio-open-data-2829">Denis Domino's benchmark</a></p>

<p lang="zh-CN">选服务时，先挑一段最难听清、又经常遇到的录音，比如多人串音的会议或电话录音，再挑一段清晰录音作对照。给每段录音准备一份人工参考稿，把同一批音频交给候选服务，按同样的规则算错词，并把这一轮的实际花费折算到每音频小时。如果分数接近，就回到参考稿看哪家更常写错必须保留的人名和术语。</p>

<p lang="en">When choosing a service, start with a hard-to-hear recording that reflects your usual work, such as a meeting with overlapping speakers or a phone call. Add a clean clip for comparison. Make a human reference transcript for each clip, send the same audio to every shortlisted service, score errors consistently, and divide the actual spend by the audio duration in hours. If the scores are close, use the references to see which service more often gets the names and terms you need to preserve wrong.</p>
