---
category: "models"
summaryEn: "XformAI-india packaged AI4Bharat’s speech-to-text models by language, with weight precisions from 16 down to 3 bits. Its model card describes the laptop and phone runs."
summaryZh: "XformAI-india 按语言打包了 AI4Bharat 的语音转文字模型，权重位宽覆盖 16 位到 3 位。模型卡交代了笔记本和手机上的试跑范围。"
tags: ["speech-recognition", "quantization", "on-device"]
titleEn: "IndicConformer XRT packs offer six weight precisions, with one recording tried on a phone"
titleZh: "IndicConformer XRT 转写包有六档位宽，手机试跑覆盖一条录音"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-07T06:00:28+08:00"
sources: [{"title": "XformAI-india/IndicConformer-xrt", "url": "https://huggingface.co/XformAI-india/IndicConformer-xrt"}, {"title": "Model, dataset or Space card", "url": "https://huggingface.co/XformAI-india/IndicConformer-xrt/raw/main/README.md"}]
---
<p lang="zh-CN">想在笔记本或手机上试跑印度语言转写，可以先查 IndicConformer-xrt 有没有目标语言的包。XformAI-india 把 AI4Bharat 的 IndicConformer 编码器和 CTC 输出整理成按语言分发的 XRT 包。每种已打包的语言都有 <code>f16</code>、<code>q8</code>、<code>q6</code>、<code>q5</code>、<code>q4</code>、<code>q3</code> 六档，文件名后缀对应权重位宽，可以据此挑选试跑文件。 <a href="https://huggingface.co/XformAI-india/IndicConformer-xrt">项目与文件</a></p>

<p lang="en">If you’re trying Indian-language transcription on a laptop or phone, start by checking whether IndicConformer-xrt has a pack for your language. XformAI-india packaged the encoder and CTC output from AI4Bharat’s IndicConformer models into language-specific XRT files. Each packaged language comes in six weight precisions, identified by the filename suffixes <code>f16</code>, <code>q8</code>, <code>q6</code>, <code>q5</code>, <code>q4</code>, and <code>q3</code>. <a href="https://huggingface.co/XformAI-india/IndicConformer-xrt">Project and files</a></p>

<p lang="zh-CN">据发布方模型卡，六档权重都在笔记本上试跑了 12 条 FLEURS 开发集录音，在搭载天玑 1200 的手机上则用了其中一条。选手机端位宽时，可把这条记录当作一次运行验证，再在目标设备上用自己的录音比较耗时和转写错误。 <a href="https://huggingface.co/XformAI-india/IndicConformer-xrt/raw/main/README.md">模型卡与试跑范围</a></p>

<p lang="en">The publisher’s model card reports that all six precisions were run on 12 recordings from the FLEURS development set on a laptop and on one of those recordings on a Dimensity 1200 phone. Treat the phone result as a check that the packs ran on that sample. Use your own recordings on the target device to compare latency and transcription errors before choosing a precision. <a href="https://huggingface.co/XformAI-india/IndicConformer-xrt/raw/main/README.md">Model card and test scope</a></p>
