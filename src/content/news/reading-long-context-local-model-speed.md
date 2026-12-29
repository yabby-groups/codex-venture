---
category: "models"
summaryEn: "Sebastian Raschka’s single-run DGX Spark measurements show why generated content matters when interpreting long-context tokens per second."
summaryZh: "Sebastian Raschka 的 DGX Spark 单次测试中，一次速度跳升与生成内容及草稿 token 接受数量有关。"
tags: ["local-models", "long-context", "benchmarks"]
titleEn: "A long-context speed jump needs more than a tokens-per-second number"
titleZh: "本地模型长上下文速度跳升，不能只看每秒 token 数"
type: "insights"
version: "DGX Spark, 4-bit models, December 2026"
verified: "2026-12-29"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-29T16:09:11+08:00"
sources: [{"title": "Three Great Local LLMs: Nemotron Cascade, Qwen4, and Muse Glimmer 1.5", "url": "https://sebastianraschka.com/blog/2026/three-great-local-llms-nemotron-cascade-qwen4-muse-glimmer.html"}]
---
<p lang="zh-CN">长上下文测试里，一次速度跳升未必意味着模型在更长输入下变快了。Sebastian Raschka 在 <a href="https://sebastianraschka.com/blog/2026/three-great-local-llms-nemotron-cascade-qwen4-muse-glimmer.html">DGX Spark 测试记录</a>中提到，Nemotron Cascade 3 在 768K 上下文时达到 48 tokens/s；当次它不断给天气日志添加行，接受了 201 个草稿 token，而 512K 测试中是 122 个。他把速度跳升与这一差异联系起来。</p>

<p lang="en">A speed jump in a long-context test does not necessarily mean a model becomes faster with more input. In his <a href="https://sebastianraschka.com/blog/2026/three-great-local-llms-nemotron-cascade-qwen4-muse-glimmer.html">DGX Spark test notes</a>, Sebastian Raschka reports that Nemotron Cascade 3 reached 48 tokens per second at 768K context. In that run it kept adding rows to a weather log and accepted 201 draft tokens, compared with 122 in the 512K test. He connects the jump in speed to that difference.</p>

<p lang="zh-CN">Raschka 使用 llama.cpp，对三个 4-bit 模型在各个上下文长度下各运行一次，并分别记录内存占用和生成速度。他也提醒，基准表现与日常使用不同。对准备部署的人来说，这些数字适合帮助提出问题，而不是预测自己机器的稳定速度：比较时要一起看硬件、量化方式、上下文长度和生成内容，单次结果也无法说明波动范围。</p>

<p lang="en">Raschka used llama.cpp and ran each of the three 4-bit models once at each context length, recording memory use and generation speed separately. He also cautions that benchmark performance differs from everyday use. For someone planning a deployment, the numbers are useful prompts for further testing, not a prediction of stable speed on another machine: comparisons need to account for hardware, quantization, context length, and generated content. A single run cannot establish the range of variation.</p>
