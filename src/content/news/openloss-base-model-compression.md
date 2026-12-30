---
category: "models"
summaryEn: "Openloss compares base models using bits per byte across code, mathematics and blogs. The measure offers a view of text prediction, with limits for anyone choosing a chat model."
summaryZh: "Openloss 用每字节比特数比较基础模型在代码、数学和博客文本上的预测能力；这个指标有助于理解模型，但不能直接替代聊天体验排名。"
tags: ["open-weight-models", "evaluation", "bits-per-byte"]
titleEn: "Openloss compares base models by how well they predict text"
titleZh: "Openloss 用文本预测能力比较基础模型"
type: "insights"
version: "项目资料，2026-12-30"
verified: "2026-12-31"
status: "current"
tested: false
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-31T04:04:16+08:00"
sources: [{"title": "Show HN: Openloss – Benchmarking 172 open-weight base LLMs by compression", "url": "https://openloss.com/"}]
---
<p lang="zh-CN">比较开放权重模型时，Openloss 给出了一种不同的读法：看模型预测文本需要多少 bits per byte，也就是平均每字节文本需要多少额外信息才能还原。数值越低，表示模型对这组文本的预测越准确。项目按代码、数学和博客文本分别展示结果。</p>

<p lang="en">Openloss offers a different way to compare open-weight models: bits per byte, or how much additional information is needed on average to reconstruct each byte of text. A lower score means the model predicted that set of text more accurately. The project separates results into code, mathematics and blog text.</p>

<p lang="zh-CN">项目介绍称，这种度量比困惑度更不受分词器差异影响，而且不需要评委模型或提示词。它只评估基础模型，而非经过聊天或指令微调的模型；因此，榜单不能直接回答哪个模型更会聊天或写作。测试文本是否未被训练见过、是否由人类编写，也会影响分数的解释。以上是对<a href="https://openloss.com/">项目资料</a>的阅读，并非独立运行或验证。</p>

<p lang="en">The project says this measure is less sensitive to tokenizer differences than perplexity and requires neither a judge model nor prompts. It evaluates base models rather than chat- or instruction-tuned models, so the rankings cannot directly tell you which model offers a better conversation or writes better prose. Whether the test text was unseen during training and written by humans also matters when interpreting scores. This is a reading of the <a href="https://openloss.com/">project material</a>, not an independent run or verification.</p>
