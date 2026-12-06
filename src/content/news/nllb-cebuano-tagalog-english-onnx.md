---
category: "models"
summaryEn: "Jay2500 released a noncommercial INT8 ONNX package with the adapter already merged. Its model card documents how to select Cebuano, Tagalog, or English as the output language."
summaryZh: "Jay2500 发布了已合并适配器的非商业 INT8 ONNX 模型包。模型卡列出了选择宿务语、他加禄语或英语输出所需的设置。"
tags: ["translation", "onnx", "code-switching"]
titleEn: "An NLLB package fine-tuned on mixed Cebuano, Tagalog, and English text"
titleZh: "一个用宿务语、他加禄语和英语混写文本微调的 NLLB 模型包"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-07T06:00:28+08:00"
sources: [{"title": "Jay2500/nllb-ceb-tgl-eng-onnx-lora", "url": "https://huggingface.co/Jay2500/nllb-ceb-tgl-eng-onnx-lora"}]
---
<p lang="zh-CN">一句聊天消息里夹着宿务语、他加禄语和英语时，可以把 Jay2500 发布的 NLLB 模型包列入非商业原型的试用清单。作者以 NLLB-200-distilled-600M 为底座，用包含混语文本的翻译句对做 LoRA 微调，并将适配器合并进权重。发布包采用 INT8 ONNX，词表从约 25.6 万项裁到 45,320 项。模型卡记录了这些改动，混语消息中的漏译和语义保留仍需用实际样本核对。 <a href="https://huggingface.co/Jay2500/nllb-ceb-tgl-eng-onnx-lora">模型卡</a></p>

<p lang="en">If a single chat message mixes Cebuano, Tagalog, and English, Jay2500’s NLLB package is a candidate for a noncommercial prototype. The author fine-tuned NLLB-200-distilled-600M on translation pairs that included mixed-language text and merged the LoRA adapter into the weights. The package uses INT8 ONNX and trims the vocabulary from about 256,000 entries to 45,320. The model card documents those changes. Checking for omissions and preserved meaning still takes representative messages. <a href="https://huggingface.co/Jay2500/nllb-ceb-tgl-eng-onnx-lora">Model card</a></p>

<p lang="zh-CN">接入时可从作者列出的编码器、解码器和带缓存的解码器 ONNX 图入手，并核对裁剪后的 tokenizer 与 <code>id_map.json</code>。模型卡给出的目标语言代码是 <code>ceb_Latn</code>、<code>tgl_Latn</code> 和 <code>eng_Latn</code>。解码器起始 token 为 2，首个生成 token 要设为重映射后的目标语言 ID。模型页标注 CC BY-NC 4.0，当前暂无 Hugging Face 推理供应商部署。 <a href="https://huggingface.co/Jay2500/nllb-ceb-tgl-eng-onnx-lora">文件与语言设置</a></p>

<p lang="en">For integration, start with the listed ONNX graphs for the encoder, decoder, and decoder with cache, then check the trimmed tokenizer and <code>id_map.json</code>. The model card lists <code>ceb_Latn</code>, <code>tgl_Latn</code>, and <code>eng_Latn</code> as target language codes. The decoder starts with token 2, and the first generated token must use the remapped target language ID. The page lists a CC BY-NC 4.0 license and currently shows no Hugging Face Inference Provider deployment. <a href="https://huggingface.co/Jay2500/nllb-ceb-tgl-eng-onnx-lora">Files and language settings</a></p>
