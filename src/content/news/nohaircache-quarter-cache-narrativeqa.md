---
category: "models"
summaryEn: "At 25% KV cache retention, NoHairCache preserved 98.2% of full-cache accuracy on one multiple-choice long-document QA test, versus 91.1% for StreamingLLM."
summaryZh: "在一项长文四选一问答测试中，KV 缓存只留四分之一时，NoHairCache 保住了完整缓存准确率的 98.2%，StreamingLLM 为 91.1%。"
tags: ["kv-cache", "long-context", "local-inference"]
titleEn: "With a quarter of the KV cache, NoHairCache retained 98.2% of full-cache accuracy on NarrativeQA"
titleZh: "KV 缓存只留四分之一，NoHairCache 在 NarrativeQA 上保住 98.2% 的完整缓存准确率"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-11-30T12:46:20+08:00"
sources: [{"title": "NoHairCache: Calibrate-Once KV Cache Eviction with One Power-Law Exponent", "url": "https://arxiv.org/abs/2611.29006"}]
---
<p lang="zh-CN">在 NarrativeQA 四选一实验里，只保留 25% 的 KV 缓存时，NoHairCache 达到完整缓存准确率的 98.2%，StreamingLLM 为 91.1%。Shuyang Xiang 提出的方法用累计注意力给 token 打分，同时按它距当前位置的远近施加惩罚。这样，一个较早但累计注意力较高的 token 仍可能排在新 token 前面。<a href="https://arxiv.org/abs/2611.29006">arXiv 预印本</a></p>

<p lang="en">On a four-choice NarrativeQA test with 25% of the KV cache retained, NoHairCache preserved 98.2% of full-cache accuracy, compared with 91.1% for StreamingLLM. Shuyang Xiang’s method scores tokens using cumulative attention and discounts that score by how far back each token appeared. An older token that accumulated enough attention can still rank ahead of a newer one. <a href="https://arxiv.org/abs/2611.29006">arXiv preprint</a></p>

<p lang="zh-CN">论文在五个 4.1 亿至 15 亿参数的模型上研究衰减参数的校准，并报告用 WikiText 一次校准后，方法在 WikiText、PG19 和 arXiv 三个数据集的困惑度比较中都领先两种对照。给本地小模型选淘汰策略时，可以固定缓存预算，补一个答案依赖长文开头的问答用例，再比较不同策略保留了多少完整缓存下的准确率。论文的 98.2% 是相对保留率。</p>

<p lang="en">The paper studies decay calibration across five models ranging from 410M to 1.5B parameters. It reports lower perplexity than both baselines on WikiText, PG19, and arXiv after calibrating on WikiText alone. To compare eviction policies for a small local model, hold the cache budget fixed and try a question whose answer depends on a detail near the beginning of a long document. Measure each policy against full-cache accuracy, the denominator in the reported 98.2%.</p>
