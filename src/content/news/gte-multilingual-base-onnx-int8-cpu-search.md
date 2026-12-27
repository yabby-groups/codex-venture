---
category: "models"
summaryEn: "An INT8 ONNX version of GTE Multilingual Base is a candidate for multilingual CPU search, but its author reports lower retrieval quality on long documents."
summaryZh: "GTE Multilingual Base 的 INT8 ONNX 版本可供 CPU 多语言搜索评估，但作者报告长文档检索质量会下降。"
tags: ["embeddings", "semantic-search", "onnx", "quantization", "multilingual"]
titleEn: "A multilingual CPU search model with a long-document caveat"
titleZh: "用 CPU 做多语言搜索，先留意这款模型的长文档限制"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-28T04:00:52+08:00"
sources: [{"title": "claaat/gte-multilingual-base-onnx-int8", "url": "https://huggingface.co/claaat/gte-multilingual-base-onnx-int8"}]
---
<p lang="zh-CN">想在 CPU 上做多语言语义搜索的开发者，可以评估 <a href="https://huggingface.co/claaat/gte-multilingual-base-onnx-int8">claaat 发布的 GTE Multilingual Base INT8 ONNX 量化版本</a>。模型卡将它定位为文本嵌入和句子相似度模型，列出的语言包括中文、英语、日语和阿拉伯语；嵌入可用于按语义而非仅按字面匹配检索文档。</p>

<p lang="en">Developers evaluating options for multilingual semantic search on a CPU can consider <a href="https://huggingface.co/claaat/gte-multilingual-base-onnx-int8">claaat’s INT8 ONNX quantization of GTE Multilingual Base</a>. Its model card describes it as a text-embedding and sentence-similarity model and lists languages including Chinese, English, Japanese, and Arabic. Embeddings can help retrieve documents by meaning rather than by literal wording alone.</p>

<p lang="zh-CN">处理长文档时需要谨慎：作者报告，在最长 4,096 token 的文档测试中，检索质量有所下降，建议改用较短片段或原始模型。该测试只针对搜索；聚类和分类未测试。硬件测量仅覆盖一款现代 CPU，未测试 ARM CPU，浏览器方面也只验证了模型能运行。因此，切分策略和目标设备上的效果仍需使用自己的文档验证。</p>

<p lang="en">Long documents need care. The author reports a drop in retrieval quality in tests with documents of up to 4,096 tokens and recommends shorter passages or the original model. The tests covered search only, not clustering or classification. Hardware measurements covered one modern CPU; ARM CPUs were not tested, and browser testing established only that the model runs. Check passage splitting and retrieval quality with your own documents on the intended device.</p>
