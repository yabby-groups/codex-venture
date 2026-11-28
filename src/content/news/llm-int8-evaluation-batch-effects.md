---
category: "models"
summaryEn: "A preprint found that batch composition and padding could change LLM.int8() answers. Both settings belong in the record when comparing quantized models."
summaryZh: "预印本报告，同批样本和序列填充都可能改变 LLM.int8() 的答案。比较量化效果时，这两项设置也值得记下来。"
tags: ["quantization", "evaluation", "small-models"]
titleEn: "The same benchmark question can get a different answer in a different LLM.int8() batch"
titleZh: "同一道评测题换个批次，LLM.int8() 的答案可能就变了"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-29T04:15:42+08:00"
sources: [{"title": "Measurement Artifacts in Trustworthiness Evaluations of Quantized Small Language Models", "url": "https://arxiv.org/abs/2611.32848"}]
---
<p lang="zh-CN">用 LLM.int8() 评测时，同一道题和哪些题一起跑，可能会改变模型的答案。一项预印本报告，仅改变序列填充也能改变答案。作者在 8 个不足 20 亿参数的指令微调模型上用同一批题比较了 FP16、LLM.int8() 和 NF4。测试中的 NF4 未出现这种批次依赖。<a href="https://arxiv.org/abs/2611.32848">arXiv 预印本</a></p>

<p lang="en">In an LLM.int8() evaluation, an answer can change depending on which other questions run in the same batch. A preprint reports that changing sequence padding alone could also change answers. The authors compared FP16, LLM.int8(), and NF4 on identical items across eight instruction-tuned models with fewer than two billion parameters. NF4 showed no batch dependence in these tests. <a href="https://arxiv.org/abs/2611.32848">arXiv preprint</a></p>

<p lang="zh-CN">计分方式也会改变评测结论。在作者的实验里，填空式计分和带字母选项的多选题计分，对量化影响的估计相关系数只有 0.10。如果本地复测发现量化后掉分，可以先让同一道题单独跑一次、随批跑一次，再固定填充规则和计分方式比较不同精度。保留批次里有哪些题，也能让别人复查这次对照。</p>

<p lang="en">Scoring can change the conclusion too. In the authors’ experiments, estimates of the quantization effect from cloze scoring and lettered multiple-choice scoring had a correlation of just 0.10. If a local benchmark shows a drop after quantization, run the same item alone and in a batch, then hold padding and scoring rules fixed when comparing precisions. Record which items shared a batch so others can check the comparison.</p>
