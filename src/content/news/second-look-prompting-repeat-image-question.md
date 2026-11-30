---
category: "models"
summaryEn: "A preprint reports higher average scores for all 12 models tested when the image–question pair appeared twice. You can compare accuracy and input costs on your own examples without retraining."
summaryZh: "一项预印本研究报告，把图片和问题整组重复后，12 个受测模型各自的平均分都提高了。想知道自己的图题是否受益，可以在不重新训练的情况下对照正确率和输入开销。"
tags: ["vision-language-models", "prompting", "research"]
titleEn: "What happens when a vision model gets the same image and question twice?"
titleZh: "让视觉模型再看一遍同一张图和同一个问题，会怎样？"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-30T15:16:08+08:00"
sources: [{"title": "Replay Before You Reply: Second-Look Prompting for Unified Multimodal Encoding", "url": "https://arxiv.org/abs/2611.30909"}]
---
<p lang="zh-CN">把同一组「图片＋问题」在输入中连续放两遍，再让视觉语言模型作答。Yicheng Zhang 等人在 11 月 23 日提交的 arXiv 预印本中，把这个无需重新训练的方法称为 Second-Look Prompting。按论文讨论的因果注意力机制，较早出现的输入无法读取后面的内容。重复一遍后，第二份图片和问题中的词元都能读取前面那组完整的图文输入。</p>

<p lang="en">Put the same image and question into the input twice, then ask the vision-language model to answer. In an arXiv preprint submitted November 23, Yicheng Zhang and colleagues call this training-free method Second-Look Prompting. Under the causal attention setup discussed in the paper, earlier input tokens cannot attend to what comes later. Repeating the pair lets tokens in the second copy attend to the complete image and question in the first.</p>

<p lang="zh-CN">作者报告，在 12 项基准测试中，9 个开源模型和 3 个专有模型各自的总体平均分都有提高。Gemini 3 Flash 在 MATH-Vision 上提高了 5.6 分，这是一个模型在单项基准上的结果。部分实验甚至把第二张图换成空白图，也观察到了收益。作者据此提出，额外的视觉词元本身也可能为推理提供计算空间。</p>

<p lang="en">The authors report that all nine open-source and three proprietary models improved their overall average across 12 benchmarks. Gemini 3 Flash gained 5.6 points on MATH-Vision, a result for one model on one benchmark. Some experiments still showed gains when the second image was blank. The authors suggest that the extra visual tokens can themselves provide room for computation.</p>

<p lang="zh-CN">如果同一个模型反复读错某类图表或截图，可以用手头有标准答案的样本做对照。固定模型和生成设置，一组输入一份图片和问题，另一组连续输入两份，比较正确率，同时记录输入用量和响应时间。是否值得保留这个改动，取决于自家样本上的收益和实际开销。</p>

<p lang="en">If your model repeatedly misreads a type of chart or screenshot, try a comparison on examples with known answers. Keep the model and generation settings fixed, send the pair once in one condition and twice in the other, then compare accuracy and record input usage and response time. The gains and costs on your own examples can tell you whether the change is worth keeping.</p>
