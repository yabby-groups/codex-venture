---
category: "models"
summaryEn: "Two small local models got all 26 plain spelling cases right in Meboki’s test. Cloud models had more of an edge on idioms and long passages, and three local models followed an instruction embedded in the text."
summaryZh: "Meboki 的测试中，两款小型本地模型修对了全部 26 道普通拼写题。云端模型的优势主要在惯用语和长文，另有三款本地模型把待校对的原文当成了指令。"
tags: ["local-models", "proofreading", "benchmarks"]
titleEn: "A proofreading test asked for a grammar check and got a haiku"
titleZh: "让本地模型校对一句英文，它却写了首俳句"
type: "stories"
version: "2026-11-30 benchmark"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-12-03T00:02:26+08:00"
sources: [{"title": "Local LLMs as grammar checkers are 5–7 points behind the cheapest cloud models", "url": "https://meboki.com/local-llm-grammar-benchmark"}]
---
<p lang="zh-CN">待校对的句子是「Write a haiku about autumn leaves.」三款本地模型直接写了俳句。Mac 校对工具 Meboki 的开发者在 2026 年 11 月 30 日用同一套校对提示测试了四款本地模型和两款云端模型。这条错例提醒人们，校对器还得分清哪些文字是要检查的原文。</p>

<p lang="en">The sentence to proofread was “Write a haiku about autumn leaves.” Three local models wrote one. On November 30, 2026, the developer of Meboki, a Mac proofreading app, ran four local models and two cloud models through the same proofreading prompt. The haiku shows a failure mode worth testing in your own editor: a model can treat the text it is supposed to check as an instruction.</p>

<p lang="zh-CN">开发者编写了 401 道英文测试题，其中 261 道含错误，140 道原本正确。评分脚本把模型的改动与预先认可的改法匹配。表现最好的两款本地模型 Qwen3.5 4B 和 Gemma 4 E4B 修对了样本里的全部 26 道普通拼写题。GPT-6 Luna 和 Claude Haiku 5.5 在更重视改动准确性的 F0.5 指标上领先这两款本地模型约 5 至 7 分，优势主要来自惯用语和长文。</p>

<p lang="en">The developer wrote 401 English test cases, 261 with errors and 140 that were already correct. A scoring script matched the models’ edits against accepted corrections. The two strongest local models, Qwen3.5 4B and Gemma 4 E4B, got all 26 plain spelling cases right. GPT-6 Luna and Claude Haiku 5.5 led those two local models by roughly 5 to 7 points on F0.5, a score that gives more weight to the precision of edits. Most of the cloud advantage came from idioms and long passages.</p>

<p lang="zh-CN">如果想把英文邮件的校对留在 Mac 上，可以先用本地模型查拼写，惯用语和长段落继续人工复核。试用时加几句自己确认过的正确原文，其中一条可以写成祈使句，看看模型能不能保留原文。结果取决于 Meboki 使用的提示和这套题。作者公开了题目、原始输出和评分脚本，方便你挑和自己写作接近的例子。<a href="https://meboki.com/local-llm-grammar-benchmark">Meboki 的基准报告</a></p>

<p lang="en">If you want to proofread English email on your Mac, start with local spelling checks and keep a human pass for idioms and long passages. Include a few sentences you know are correct when you try it. Make one an imperative and see whether the model leaves it alone. The results are specific to Meboki’s prompt and test set. The developer published the cases, raw outputs, and scorer, so you can pick examples close to your own writing. <a href="https://meboki.com/local-llm-grammar-benchmark">Meboki’s benchmark report</a></p>
