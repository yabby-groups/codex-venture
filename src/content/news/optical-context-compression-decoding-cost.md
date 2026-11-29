---
category: "models"
summaryEn: "In a five-model preprint study, image input cost more than text for two models on QuALITY under the authors’ pricing assumptions. A cost comparison needs to cover generation as well as input."
summaryZh: "一项覆盖五个模型的预印本研究发现，按作者采用的定价假设，其中两个模型在 QuALITY 上读图比读文本更贵。评估压缩收益时，输入和生成都要计入账单。"
tags: ["vision-language-models", "long-context", "inference-cost"]
titleEn: "Turning long documents into images can raise the model bill"
titleZh: "长文档转成图片，省下的输入费可能被推理吃掉"
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-11-29T17:15:53+08:00"
sources: [{"title": "When Does Optical Context Compression Pay Off? A Decode-Aware Cost Analysis of Reasoning VLMs", "url": "https://arxiv.org/abs/2611.30130"}]
---
<p lang="zh-CN">把同一份长文档渲染成图片后，四个受测通用视觉语言模型的解码长度增至纯文本输入时的 1.5 至 3.5 倍。11 月 24 日的 arXiv 预印本摘要报告，实验覆盖五个模型和两个长上下文基准。按作者采用的典型输出定价计算，在 QuALITY 基准上，五个模型中有两个用图片输入反而更贵。</p>

<p lang="en">When the same long document was rendered as an image, the four general-purpose vision-language models tested generated 1.5 to 3.5 times as many tokens as they did with text input. The November 24 arXiv preprint abstract describes tests across five models and two long-context benchmarks. Under the authors’ typical output-pricing assumptions, image input cost more for two of the five models on QuALITY.</p>

<p lang="zh-CN">作者还让 Kimi-K3 改读它自己从图片转录出的文本，推理长度和答题准确率都回到了纯文本输入时的水平。给批量文档处理估算成本时，可以用同一批文档和问题分别跑文本与图片输入，按实际费率合计输入、推理和最终答案的费用，再对照答题准确率。这样算出的盈亏取决于自己的模型、价格和文档。</p>

<p lang="en">The authors also gave Kimi-K3 its own transcription of the image as text. Both reasoning length and answer accuracy returned to their text-input levels. To estimate costs for a document pipeline, run the same documents and questions in both formats, price the input, reasoning, and final answers at your actual rates, and compare answer accuracy. The break-even point will depend on your model, prices, and documents.</p>
