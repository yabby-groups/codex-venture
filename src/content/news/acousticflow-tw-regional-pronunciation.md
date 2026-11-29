---
category: "audio"
summaryEn: "AcousticFlow-TW adds automatic tone sandhi marking and regional accent selection for Taiwanese Hokkien. The weights are gated and restricted to research evaluation."
summaryZh: "AcousticFlow-TW 提供台语自动变调标记和地域腔调选择。权重须申请，仅供研究评估。"
tags: ["text-to-speech", "taiwanese-hokkien", "acousticflow-tw"]
titleEn: "AcousticFlow-TW marks tone changes and lets you choose a Taiwanese Hokkien accent"
titleZh: "AcousticFlow-TW 会标记台语连读变调，还能选地域腔"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-11-29T23:31:46+08:00"
sources: [{"title": "voidful/acousticflow-tw-20261125", "url": "https://huggingface.co/voidful/acousticflow-tw-20261125"}]
---
<p lang="zh-CN">据 voidful 的公开模型卡，11 月 25 日发布的 AcousticFlow-TW 把两项台语发音控制放进语音前端。它会自动标记连读时的变调，也允许选择地域腔调。对要录台语旁白的团队，可以拿含连续词组和在地地名的短稿，试听变调和选定腔调下的读法。<a href="https://huggingface.co/voidful/acousticflow-tw-20261125">官方模型卡</a></p>

<p lang="en">According to voidful’s public model card, the November 25 release of AcousticFlow-TW brings two Taiwanese Hokkien pronunciation controls into its speech frontend. It automatically marks tone changes in connected speech and lets users select a regional accent. For a voice-over evaluation, a short script with multiword phrases and local place names gives listeners something concrete to check in the selected accent. <a href="https://huggingface.co/voidful/acousticflow-tw-20261125">Official model card</a></p>

<p lang="zh-CN">模型卡列出了台湾华语与英语混读。台语、华语和英语放在同一段时的输入格式和效果仍待确认。卡中台语分数来自自动识别器，本文依据模型卡，未运行或试听。输出为 16 kHz，权重申请需人工审核，仅供研究评估，且禁止再分发。</p>

<p lang="en">The card lists Mandarin–English code-switching. The input format and results for a single passage mixing Taiwanese Hokkien, Mandarin and English remain unverified. The published Taiwanese Hokkien scores come from automatic recognizers. This report is based on the model card, without a test run or listening evaluation. Output is 16 kHz, and access to the weights requires manual approval. The weights are restricted to research evaluation, and redistribution is prohibited.</p>
