---
category: "models"
summaryEn: "In a six-model study, changing the system-prompt date flipped a median of 6.6% of items between correct and incorrect. The authors recommend pinning and logging the date for reruns."
summaryZh: "一项覆盖六个模型的研究发现，换一个系统提示词日期，答对与答错发生互换的题目比例中位数为 6.6%。作者建议复跑时固定并记录日期。"
tags: ["llm-evaluation", "reproducibility", "system-prompts"]
titleEn: "A new date in the system prompt can change which questions a model gets right"
titleZh: "系统提示词换个日期，模型答对的题就可能变了"
editorial: {"score": 89, "tier": "featured", "audience": "core"}
published: "2026-11-29T06:45:16+08:00"
sources: [{"title": "The Date You Didn't Set: The System-Prompt Date as a Hidden Variable in LLM Evaluation", "url": "https://arxiv.org/abs/2611.31254"}]
---
<p lang="zh-CN">评测脚本一行没改，隔天发给模型的系统提示词却可能换了日期。一篇 arXiv 预印本在固定其余提示词内容、解码设置和运行配置的条件下，对六个指令微调模型和四套基准测试了日期的影响。换用两个处于 2024 至 2026 年的常规日期，答对与答错发生互换的题目比例中位数为 6.6%。这个数字衡量逐题变化。答对和答错的翻转可以相互抵消，总分相近的两轮评测也可能在不同题目上出错。</p>

<p lang="en">An evaluation script can stay exactly the same while the date it sends in the system prompt changes overnight. An arXiv preprint tested the effect on six instruction-tuned models across four benchmarks, holding the rest of the prompt, decoding settings, and run configuration fixed. Switching between two ordinary dates in 2024–2026 changed a median of 6.6% of items from correct to incorrect or vice versa. That figure measures item-level changes. Flips in opposite directions can cancel out, leaving two runs with similar scores and different errors.</p>

<p lang="zh-CN">作者检查的 11 套评测框架都没有固定这个日期。在论文的实验设置中，固定日期和其余配置后，复跑结果逐字节一致。维护回归测试时，可以先核对运行时真正发出的系统提示词，把注入日期固定下来并记入运行记录。比较复跑结果时，也值得检查具体哪些题目翻转。</p>

<p lang="en">None of the 11 evaluation stacks the authors audited pinned the date. In the study setup, fixing the date along with the rest of the configuration produced byte-for-byte identical reruns. For regression tests, start by checking the system prompt actually sent at runtime, then pin the injected date and record it with the run. When comparing reruns, check which items flipped as well as the aggregate score.</p>
